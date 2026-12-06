# Additional rendered-output correction

Run #161 (head 6bca630ffa1a3e6e115f8167a80d0f3cec27aedc) passed Quarto rendering and progressed beyond the Chapter 39 output after its correction, but the existing HTML guard then found NumPy scalar reprs in Chapter 54's Wilson interval output. The interval arrays were rounded correctly; converting each rounded array to a native list now makes the rendered values portable. No test was weakened. Re-run the full build, rendered-HTML checks, browser checks, and Pages deployment on the corrected main before claiming acceptance.
