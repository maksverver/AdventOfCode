Start with red (also ensures empty input is processed correctly)
>+>

Input loop (ends at EOF which must write or preserve zero)
>,[
    <+++++> chr(98) = b = 5
    +>+++++++++[-<----------->]<[
        <-> chr(103) = g = 4
        -----[
            <--> chr(111) = o = 2
            --------[
                <-> chr(114) = r = 1
                ---[
                    <+++++> chr(118) = v = 6
                    ----[
                        <---> chr(121) = y = 3
                        --- [
                            ignore invalid character
                            [-] < [-] >
                        ]
                    ]
                ]
            ]
        ]
    ]
    <<[>]>
,]

>+<< first digit of answer

<<[>

    Tape contains: x y (z) 0 0 1 a 1 b 1 c
    where x y z are the input colors and a b c the output digits from l
    will add 6 to z and subtract y then reduce so the sum is at most 6

    ++++++
    <[->->+<<]
    >>[-<<+>>]<

    subtract 6 if larger than 6
    [->+<[->+<[->+<[->+<[->+<[->+<[ >[-]< [->+<] ]]]]]]]

    Tape contains: x y (step ) 0 0 1 a 1 b 1 c

    add step to first digit
    >[->>>+<<<]>>

    reduce digits modulo 10
    [
        ->
        [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-
            subtract 10
            <[-]> [-<+>]
            >[-]+>+<<  increment next digit
        ] ] ] ] ] ] ] ] ] ]

        <[->+<]+>>
    ]

    <<[<<]>>

    move digits left
    [
        -<+>
        >[-<+>]
        >
    ]
    <<< [<<] <<

    add to answer
]


>- remove the 1 (red) we placed at the start (not necessary)
>>>

print digits in reverse
[>>]<<[
    +++++++[->++++++<]>.
    [-] clear (not necessary)
    <<<
]
print newline
++++++++++.

[-]  clear (not necessary)
<< move back to start (not necessary)
