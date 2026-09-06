# Polynomial Regression Worksheet

This directory contains the editable LaTeX source for the CSC 172 Multiple Linear and Polynomial Regression worksheet.

Student identity, course name, and worksheet title are grouped near the top of
`PolynomialRegression.tex` under **Worksheet metadata**. Edit those commands to
reuse the template for another student or activity.

## Compile the PDF

From the repository root, run:

```bash
cd src/csc172_1stSem_beira/PolynomialRegression
pdflatex -interaction=nonstopmode -halt-on-error PolynomialRegression.tex
pdflatex -interaction=nonstopmode -halt-on-error PolynomialRegression.tex
```

The second run refreshes cross-references such as the `Page X of Y` footer. The generated file is:

```text
src/csc172_1stSem_beira/PolynomialRegression/PolynomialRegression.pdf
```

Open that PDF with any PDF viewer to review the rendered worksheet. Edit `PolynomialRegression.tex`, then rerun the two commands whenever you want to regenerate the PDF.

## Entering answers

Use a blank box when you still need space to write:

```latex
\answerbox[5]
```

Use `\filledanswerbox` when the answer is already written in LaTeX. The box
fits the answer's actual height:

```latex
\filledanswerbox{Your answer goes here.}
```

## Optional cleanup

To remove generated auxiliary files after compiling:

```bash
rm -f PolynomialRegression.aux PolynomialRegression.log PolynomialRegression.out
```

Do not remove `PolynomialRegression.tex`; it is the editable source file.
