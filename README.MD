# RNOTE FILE OPTIMIZER
Rnote file optimizer is exactly what the name is, a program to help make rnote files smaller by 6%[^1]. Current work on only the latest version of Rnote files.

## HOW TO INSTALL
`python -m venv venv `

`source venv/bin/activate `

`pip install -r requirements.txt`

`flatpak override --user --filesystem=home com.github.flxzt.rnote`

You must have Rnote installed through flatpak for the verification to work!

## HOW TO RUN
`python main.py FILENAMEHERE (-s or -t)`

`-s` is for running in silent mode (no cmd outputs)
`-t` is for running in test mode (made mostly for `verify.py`)

## Test Result
How much smaller is the file on average:

V1: 6.445% [^2]
V2: 6.445% [^2]

[^1]: Running verify.py on groups of different files of different sizes shows an average around 6%
[^2]: This test was only done with 2 files, a larger test will be runned in the future!