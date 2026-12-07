# Terrible ad-hoc solution for day 7 that works for my input but not in general.

import sys

class Point:
    def __init__(self, p_or_x, y=None):
        if y is not None:
            if type(p_or_x) not in (float, int) or type(y) not in (float, int):
                raise TypeError()
            self.x = p_or_x
            self.y = y
        elif type(p_or_x) is tuple and len(p_or_x) == 2:
            self.x = p_or_x[0]
            self.y = p_or_x[1]
        elif type(p_or_x) == Point:
            self.x = p_or_x.x
            self.y = p_or_x.y
        else:
            raise ValueError()

    def __eq__(self, other): return tuple(self) == tuple(other)
    def __ne__(self, other): return tuple(self) != tuple(other)
    def __lt__(self, other): return tuple(self) <  tuple(other)
    def __le__(self, other): return tuple(self) <= tuple(other)
    def __gt__(self, other): return tuple(self) >  tuple(other)
    def __ge__(self, other): return tuple(self) >= tuple(other)
    def __hash__(self): return self.x * 31337 + self.y

    def __add__(self, other):
        x, y = other
        return Point(self.x + x, self.y + y)

    def __sub__(self, other):
        x, y = other
        return Point(self.x - x, self.y - y)

    def __mul__(self, i):
        return Point(self.x * i, self.y * i)

    def __truediv__(self, i):
        return Point(Point._keep_int(self.x / i), Point._keep_int(self.y / i))

    def __floordiv__(self, i):
        return Point(self.x // i, self.y // i)

    def __neg__(self):
        return Point(-self.x, -self.y)

    def __iter__(self):
        return iter((self.x, self.y))

    @staticmethod
    def _keep_int(i):
        j = int(i)
        return j if i == j else i

    @staticmethod
    def parse(s):
        x, y = map(int, s.split(','))
        return Point(x, y)

    def __repr__(self): return f'Point({repr(self.x)}, {repr(self.y)})'
    def __str__(self): return f'{self.x},{self.y}'


lines = [line.strip() for line in sys.stdin]

nodes = set()
location = {}    # location[a] == (1, 2)
distance = {}    # distance[a, b] => (dx, dy)
between = set()  # (a, b, c) = b lies between a and c

iterations = 0
changed = -1

def SetChanged():
    global changed
    changed = iterations

def HasLocation(a):
    return a in location

def GetLocation(a):
    return location[a]

def SetLocation(a, pos):
    old_pos = location.get(a)
    if old_pos is None:
        location[a] = Point(pos)
        SetChanged()
        return True
    else:
        assert old_pos == pos
        return False

def IsBetween(a, b, c):
    return (a, b, c) in between

def SetBetween(a, b, c):
    if (a, b, c) in between:
        return False
    between.add((a, b, c))
    between.add((c, b, a))
    SetChanged()
    return True

def HasDistance(a, b):
    return (a == b) or ((a, b) in distance)

def GetDistance(a, b):
    if a == b: return Point(0, 0)
    return distance[a, b]

def SetDistance(a, b, dxy):
    if a == b:
        assert dxy == Point(0, 0)
        return False

    if (a, b) in distance or (b, a) in distance:
        assert distance[a, b] == dxy and distance[b, a] == -dxy
        return False

    distance[a, b] =  dxy
    distance[b, a] = -dxy
    SetChanged()
    return True


# Parse input
for line in lines:
    what, where = line.strip().split(' is ')
    nodes.add(what)
    if where.startswith('at '):
        pos = Point.parse(where.removeprefix('at '))
        SetLocation(what, pos)
        continue
    if where.startswith('between '):
        a, c = where.removeprefix('between ').split(' and ')
        assert (a, what, c) not in between
        assert (c, what, a) not in between
        SetBetween(a, what, c)
        nodes.add(a)
        nodes.add(c)
        continue
    if 'from' in where:
        dist, other = where.split(' from ')
        assert (what, other) not in distance
        SetDistance(other, what, Point.parse(dist))
        nodes.add(other)
        continue
    print('Unparseable line!', line)
    sys.exit(1)

# Repeatedly derive new facts from the known facts, until no more changes occur.
iterations = 0
while changed == iterations:
    iterations += 1

    for (a, b), d in distance.items():
        if HasLocation(a):
            SetLocation(b, GetLocation(a) + d)
        if HasLocation(b):
            SetLocation(a, GetLocation(b) - d)

    for (a, b, c) in between:
        if HasLocation(a) and HasLocation(b):
            p = GetLocation(a)
            q = GetLocation(b)
            SetLocation(c, q + (q - p))
        if HasLocation(a) and HasLocation(c):
            SetLocation(b, (GetLocation(a) + GetLocation(c)) / 2)
        if HasLocation(b) and HasLocation(c):
            p = GetLocation(b)
            q = GetLocation(c)
            SetLocation(a, p + (p - q))
        if HasDistance(a, c):
            d = GetDistance(a, c)
            SetDistance(a, b, d / 2)
            SetDistance(b, c, d / 2)
        if HasDistance(a, b):
            d = GetDistance(a, b)
            SetDistance(a, c, d * 2)
            SetDistance(b, c, d)
        if HasDistance(c, b):
            d = GetDistance(c, b)
            SetDistance(c, a, d * 2)
            SetDistance(b, a, d)

    for a in nodes:
        if HasLocation(a):
            for b in nodes:
                if HasLocation(b):
                    SetDistance(a, b, GetLocation(b) - GetLocation(a))
                elif HasDistance(a, b):
                    SetLocation(b, GetLocation(a) + GetDistance(a, b))
        else:
            for b in nodes:
                if not HasLocation(b) and HasDistance(a, b):
                    for c in nodes:
                        if not HasLocation(c) and HasDistance(b, c):
                            SetDistance(a, c, GetDistance(a, b) + GetDistance(b, c))

    for a in nodes:
        for b in nodes:
            if a != b and HasDistance(a, b) and GetDistance(a, b) == (0, 0):
                if HasLocation(a):
                    SetLocation(b, GetLocation(a))
                new_between = []
                for x, y, z in between:
                    if x == a and (b, y, z) not in between: new_between.append((b, y, z))
                    if y == a and (x, b, z) not in between: new_between.append((x, b, z))
                    if z == a and (x, y, b) not in between: new_between.append((x, y, b))
                # do this in a separate pass because we are not allowed to
                # modify the set while iterating over it
                if new_between:
                    for x, y, z in new_between:
                        SetBetween(x, y, z)

    for a, b, c in between:
        for d, e, f in between:
            if a != d and b == e and c == f:
                SetDistance(a, d, Point(0, 0))
            if a == d and b != e and c == f:
                SetDistance(b, e, Point(0, 0))
            if a == d and b == e and c != f:
                SetDistance(c, f, Point(0, 0))

    for a, b, c in between:
        for d, e, f in between:
            if HasDistance(a, d) and HasDistance(c, f) and not HasDistance(b, e):
                SetDistance(b, e, (GetDistance(a, d) + GetDistance(c, f))/2)


for what in 'SHOVEL', 'X':
    if not HasLocation(what):
        print(f'{what} not found!')
        sys.exit(1)
    print(GetLocation(what))
