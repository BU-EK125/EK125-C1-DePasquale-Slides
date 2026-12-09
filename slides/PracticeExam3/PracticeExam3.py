import marimo

__generated_with = "0.25.0"
app = marimo.App(
    html_head_file="../../colab_button.html",
    width="full",
    layout_file="layouts/PracticeExam3.slides.json",
    css_file="custom.css",
)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # EK125 Exam 3

    ### Practice Exam Walkthrough

    Questions, solutions, and tips

    📖 Work through each problem yourself using the practice exam, then
    use this deck to check your answer and pick up a few extra tips.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 1: True/False (a)

    In MATLAB, `hold on` is needed so that a second plot command
    draws on the same axes instead of replacing the first line.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    Without `hold on`, a second `plot()` call replaces the first
    line instead of adding to it.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (b)

    The matplotlib call `plt.xlim(0, 5)` and the MATLAB call
    `xlim([0 5])` both set the x-axis range from 0 to 5.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    Same idea, different calling convention: matplotlib takes two
    separate arguments, MATLAB takes one two-element vector.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (c)

    In MATLAB, `x = 1:4:12` creates the vector `[1 5 9 13]`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    1, then 5, then 9 -- the next value (13) is past the end value
    12, so the sequence stops at 9: `[1 5 9]`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (d)

    In MATLAB, `[1 2 3] * [4; 5; 6]` returns `32`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    A 1x3 row times a 3x1 column is matrix multiplication: the
    inner dimensions (3 and 3) agree, and the result is the 1x1
    weighted sum `1*4 + 2*5 + 3*6 = 32`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (e)

    In MATLAB, `ones(2, 3)` creates a 3x2 matrix of ones.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    `ones(m, n)` is `m` rows by `n` columns -- `ones(2, 3)` is
    2x3, not 3x2.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (f)

    Given a matrix `mat`, the expression `mat(:)` returns all of
    its elements as a row vector.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    `mat(:)` always returns a **column** vector, reading the
    matrix column by column.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (g)

    In matplotlib, `plt.subplot(1, 3, 3)` selects the rightmost of
    three side-by-side panels.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    `subplot(1, 3, 3)` is 1 row, 3 columns, panel index 3 -- the
    last (rightmost) of the three.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 1: True/False (h)

    For a square matrix `A`, the expressions `A^2` and `A.^2`
    always give the same result.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    `A^2` is matrix multiplication (`A*A`); `A.^2` squares every
    element individually. The dot is exactly what tells MATLAB
    which one you mean.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (a)

    What does `linspace(0, 1, 6)` create?

    A. `[0 0.25 0.5 0.75 1.0]`
    B. `[0 0.2 0.4 0.6 0.8 1.0]`
    C. `[0 1 2 3 4 5 6]`
    D. `[0 0.1667 0.3333 0.5 0.6667 0.8333]`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ B

    6 evenly spaced values from 0 to 1 (inclusive) means 5 equal
    gaps of `1/5 = 0.2`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (b)

    Which Python statement is equivalent to the MATLAB line
    `plot(x, y, 'm-.d')`?

    A. `plot(x, y, 'm-.d')`
    B. `plt.plot(y, x, 'm-.d')`
    C. `plt.plot(x, y, 'm-.d')`
    D. `plt.plot(x, y, color='m')`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    matplotlib accepts the exact same style string MATLAB does --
    `'m-.d'` is magenta, dash-dot line, diamond markers, in either
    language. Only the `plt.` prefix and `import` line are new.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (c)

    Given `A = [1 2 3; 4 5 6];` and `b = [7; 8];`, which statement
    runs without an error?

    A. `C = [A; b];`
    B. `C = [A, b];`
    C. `C = [A; b'];`
    D. `C = [b; A];`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ B

    `A` is 2x3 and `b` is 2x1 -- same row count, so `[A, b]` stacks
    them side by side into a 2x4 result. Every other option tries
    to stack rows with mismatched column counts.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (d)

    Given `mat = [5 2 8; 1 9 3];`, what does `min(mat)` return?

    A. `[2; 1]`
    B. `1`
    C. `[1 9 3]`
    D. `[1 2 3]`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ D

    With no dimension given, `min` on a matrix defaults to
    column-wise: `min(5,1)=1`, `min(2,9)=2`, `min(8,3)=3`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (e)

    Which matplotlib call makes a histogram with 20 bins?

    A. `plt.hist(data, bins=20)`
    B. `plt.hist(data, numbins=20)`
    C. `plt.hist(data, size=20)`
    D. `plt.bar(data, 20)`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ A

    `bins` is the keyword matplotlib's `hist` expects -- MATLAB's
    `histogram(data, 30)` takes the bin count positionally instead.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (f)

    Given `v = [3 8 1 6 4];`, what does `v(end:-2:1)` return?

    A. `[3 1 4]`
    B. `[4 6 1 8 3]`
    C. `[4 1 3]`
    D. An error
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    `end` is `5` here. Stepping by `-2` from index 5 down to 1
    visits indices 5, 3, 1 -- values `4, 1, 3`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 2: Multiple Choice (g)

    Which plot type best shows how deflection depends on applied
    load for 40 beams?

    A. Histogram
    B. Pie chart
    C. Scatter plot
    D. Bar chart
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    Deflection vs. load is a relationship between two numeric
    variables, one point per beam -- exactly what a scatter plot
    is for.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 2: Multiple Choice (h)

    If `A` is 3x2 and `B` is 3x2, what is the size of `A' * B`?

    A. 3x3
    B. 2x2
    C. 3x2
    D. An error
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ B

    `A'` transposes to 2x3. `(2x3) * (3x2)`: inner dimensions (3
    and 3) agree, outer dimensions (2 and 2) give the result's
    shape.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 3: Expression Evaluation (a)

    ```matlab
    w = [6, 1, 8, 3, 7];
    w(end-1:end)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `[3 7]`

    `end` is 5, so `end-1:end` is `4:5` -- the last two elements.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 3: Expression Evaluation (b)

    ```matlab
    N = [2, 4; 6, 8; 1, 3];
    N + [1; 2]
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ `ERROR`

    `N` is 3x2 and `[1; 2]` is 2x1 -- the **row counts** (3 vs. 2)
    don't match and neither side is a single row or column of the
    right length, so implicit expansion has nothing to grab onto.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 3: Expression Evaluation (c)

    ```matlab
    sum(N > 3)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `[1 2]`

    `N > 3` is column-wise logical: column 1 has one value over 3
    (`6`); column 2 has two (`4`, `8`). `sum` then adds each
    column's `0`s and `1`s.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 3: Expression Evaluation (d)

    ```matlab
    cumsum(w)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `[6 7 15 18 25]`

    Running total of `w = [6 1 8 3 7]`: `6`, `6+1=7`, `7+8=15`,
    `15+3=18`, `18+7=25`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 4: Code Tracing

    ```matlab
    A = [5, 2, 9; 1, 7, 4; 8, 3, 6];
    B = A([1 3], 2:3);
    A(A < 4) = -1;
    c = sum(A, 2);
    d = min(B);
    e = B(:)';
    ```

    Five variables, each built on the ones before. Reused across
    the next five slides.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Keep this setup in mind

    Each part below reuses `A` exactly as it stands *after* the
    previous line has already run -- `B` is pulled out before `A`
    gets modified.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 4 (a): `B = A([1 3], 2:3)`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `B = [2 9; 3 6]`

    Rows 1 and 3 of `A`, columns 2 and 3: row 1 gives `[2 9]`, row
    3 gives `[3 6]`. This runs *before* the next line changes `A`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 4 (b): `A(A < 4) = -1`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `A = [5 -1 9; -1 7 4; 8 -1 6]`

    Logical indexing: every element less than 4 (the `2`, the
    first `1`, and the `3`) gets replaced with `-1`, in place.
    `4` itself is not less than 4, so it's untouched.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 4 (c): `c = sum(A, 2)`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `c = [13; 10; 13]`

    Dimension 2 means row-wise: `5-1+9=13`, `-1+7+4=10`,
    `8-1+6=13` -- using the already-updated `A` from part (b).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 4 (d): `d = min(B)`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `d = [2 6]`

    Column-wise min of `B = [2 9; 3 6]`: `min(2,3)=2`,
    `min(9,6)=6`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 4 (e): `e = B(:)'`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ `e = [2 3 9 6]`

    `B(:)` reads column by column -- column 1 gives `2, 3`, column
    2 gives `9, 6` -- then the trailing `'` transposes that column
    into a row.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 5: Vector and Matrix Operations (a)

    Create a row vector `t` from 0 to 5 in steps of 0.25. Then
    create `p` where each element is `e^(-t)*cos(4t)` for the
    corresponding element of `t`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    t = 0:0.25:5;
    p = exp(-t) .* cos(4*t);
    ```

    Both `exp` and `cos` apply element-by-element on their own,
    but the multiplication between them needs the dot -- `p` is
    built from two arrays of matching size, combined element by
    element, not as a matrix product.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 5 (b)

    The matrix `temps` has one row per day, one column per sensor.
    Create a row vector `sensorMax` holding the largest reading of
    each sensor (each column).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    sensorMax = max(temps);
    ```

    `max` with no dimension already defaults to column-wise -- one
    answer per sensor is exactly MATLAB's default behavior here,
    no extra argument needed.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 5 (c)

    Using the same `temps`, store in `pctLow` the percentage of
    elements in the **entire matrix** that are less than 0.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    pctLow = 100 * sum(temps(:) < 0) / numel(temps);
    ```

    `temps(:)` flattens the whole matrix first -- this time the
    question asks for one overall percentage, not one per column,
    so the column-wise default has to be bypassed on purpose.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 5 (d)

    Given column vectors `a` and `b` of the same length, create a
    matrix `pairs` whose first column is `a` and second column is
    `b`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    pairs = [a, b];
    ```

    Two column vectors, same row count -- `[a, b]` concatenates
    them side by side into a two-column matrix.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 5 (e)

    `parts` has one row per order, columns for bolts/nuts/washers.
    `price = [0.25, 0.10, 0.05]` holds unit prices. Using matrix
    multiplication, create a column vector `cost` -- the total
    cost of each order.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    cost = parts * price';
    ```

    This is the **weighted-sum** pattern from Class 24: each
    order's row, multiplied and summed against the price column,
    one grade-style total per row -- exactly like a matrix times a
    vector.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 6: Python to MATLAB Plotting

    ```python
    import matplotlib.pyplot as plt
    plt.figure()
    plt.subplot(1, 2, 1)
    plt.plot(x, T, 'g-.', linewidth=3)
    plt.xlabel('Position (cm)')
    plt.title('Rod Temperature')
    plt.xlim(0, 10)

    plt.subplot(1, 2, 2)
    plt.plot(x, Ta, 'ms', label='Sample A')
    plt.plot(x, Tb, 'c-*', label='Sample B')
    plt.xlabel('Position (cm)')
    plt.ylabel('Temperature (C)')
    plt.grid(True)
    plt.legend()
    plt.show()
    ```

    Write the equivalent MATLAB code.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ Answer

    ```matlab
    figure
    subplot(1, 2, 1)
    plot(x, T, 'g-.', 'LineWidth', 3)
    xlabel('Position (cm)')
    title('Rod Temperature')
    xlim([0 10])

    subplot(1, 2, 2)
    plot(x, Ta, 'ms')
    hold on
    plot(x, Tb, 'c-*')
    xlabel('Position (cm)')
    ylabel('Temperature (C)')
    grid on
    legend('Sample A', 'Sample B')
    ```

    Four things change shape, not meaning: `linewidth=3` becomes
    the name-value pair `'LineWidth', 3`; `xlim(0, 10)` becomes
    one vector `xlim([0 10])`; each plot's own `label=` moves into
    a single `legend(...)` call at the end; and the second
    `plot()` needs `hold on` first, since MATLAB has no per-call
    `label` to accumulate the way matplotlib does. No `show()`
    needed either way you slice it.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (a)

    The name of a function's output variable must match the name
    of the file the function is saved in.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    It's the **function name** that must match the filename, not
    an output variable's name -- `area = calculateArea(r)` is
    perfectly fine saved as `calculateArea.m`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (b)

    A variable named `count` created in a script can be used
    inside a function called by that script, even if `count` is
    not passed as an input.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    Every function gets its own workspace -- a variable has to be
    passed in as an argument (or read with `global`) to be seen
    inside the function at all.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (c)

    The header `result = scale(x, k)` describes a function with
    two inputs and one output.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    `x` and `k` are the two inputs in parentheses; `result` is the
    single output named before the `=`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (d)

    In MATLAB, several lines can be commented out at once by
    placing them between `%{` and `%}`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    `%{` / `%}` is MATLAB's block-comment pair -- everything
    between the two lines is ignored.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (e)

    The statement `save('results.mat')`, with no variable names
    listed, saves every variable in the workspace.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    Naming variables after the filename saves just those; leaving
    the list off saves the whole workspace.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (f)

    `fopen` returns `0` if the file cannot be opened.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    A failed `fopen` returns `-1`, not `0` -- worth checking for
    before you try to `fprintf` or `fgetl` on a file that never
    actually opened.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (g)

    The format specifier `%d` in `fprintf` always prints a whole
    number, so `fprintf('%d', 2.5)` prints `2`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ False

    `%d` doesn't round or truncate a non-integer -- it falls back
    to exponential notation instead, printing something like
    `2.500000e+00`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 7: True/False (h)

    `readmatrix` can read a `.csv` file directly into a numeric
    matrix without first calling `fopen`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ True

    `readmatrix('file.csv')` handles opening, reading, and closing
    the file itself -- no `fopen`/`fclose` pair needed.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (a)

    Given `F = 7;`, which statement prints `Load: 7 N` followed by
    a newline?

    A. `fprintf('Load: F N\\n');`
    B. `fprintf('Load: %d N\\n');`
    C. `fprintf('Load: %s N\\n', 'F');`
    D. `fprintf('Load: %d N\\n', F);`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ D

    `%d` is a placeholder that needs its own argument after the
    format string -- `F` has to be passed in, not written
    literally inside the quotes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (b)

    `temps.txt` holds only numbers separated by spaces, no header
    line. Which statement reads it into a numeric matrix?

    A. `data = fopen('temps.txt');`
    B. `data = fprintf('temps.txt');`
    C. `data = load('temps.txt');`
    D. `data = save('temps.txt');`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    `load` is exactly for simple, header-free numeric text --
    `fopen` would just give a file identifier, not the data
    itself.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (c)

    A function has the header `[area, perim] = rectInfo(L, W)`.
    Which call stores only the perimeter in `p`?

    A. `p = rectInfo(3, 4);`
    B. `[~, p] = rectInfo(3, 4);`
    C. `[p] = rectInfo(3, 4);`
    D. `p = perim(3, 4);`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ B

    `~` is a placeholder that throws away an output you don't
    want -- it skips `area`, so the second position, `p`, catches
    `perim`. `[p] = rectInfo(3, 4)` (C) would catch `area` instead,
    since outputs fill in from the left.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (d)

    After running `save('trial.mat', 'v', 't'); clear;
    load('trial.mat');` which statement is true?

    A. `v` and `t` are both in the workspace as ordinary variables
    B. Only `v` is in the workspace
    C. A structure named `trial` is in the workspace
    D. The workspace is empty, because `clear` ran last
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ A

    `save` wrote both `v` and `t` into `trial.mat`; `clear` wipes
    the workspace, but the following `load('trial.mat')` with no
    output variable brings both right back as ordinary variables
    (only `data = load(...)` would wrap them in a struct instead).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (e)

    ```matlab
    function y = addOne(x)
        x = x + 1;
    end

    a = 5;
    b = addOne(a)
    ```

    A. `b = 6`
    B. `b = 5`
    C. An error, because the output `y` is never assigned a value
    D. `b = []`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    The function modifies its local copy of `x` but never assigns
    anything to `y`, the declared output -- MATLAB errors the
    moment the caller asks for a value that was never produced.
    Pass-by-value means `a` itself was never at risk either way.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (f)

    What does `fprintf('%.3f\\n', 2/3)` print?

    A. `0.666`
    B. `0.667`
    C. `0.6667`
    D. `2/3`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ B

    `%.3f` means exactly 3 digits after the decimal, rounded --
    `2/3 = 0.6666...` rounds to `0.667`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 8: Multiple Choice (g)

    What does `sort([4 1 3; 2 5 0], 2, 'descend')` return?

    A. `[4 5 3; 2 1 0]`
    B. `[5 4 3; 2 1 0]`
    C. `[0 1 2; 3 4 5]`
    D. `[4 3 1; 5 2 0]`
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ D

    Dimension 2 sorts each **row**, descending: `[4 1 3]` becomes
    `[4 3 1]`, `[2 5 0]` becomes `[5 2 0]`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 8: Multiple Choice (h)

    The same 6-line calculation appears in three different
    scripts. According to the modular-design guidelines from
    class, what is the main benefit of moving it into its own
    function?

    A. The scripts can then share variables through the workspace
    B. The function will no longer need any inputs
    C. A fix or change only has to be made in one place
    D. MATLAB runs code inside functions without checking for
       errors
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ C

    One function, called from three places, means one place to
    fix a bug or change the logic -- the whole point of avoiding
    copy-paste.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 9: Write a Function

    A thermocouple logs temperatures, but some readings are bad.
    Write `cleanTemps(temps, lo, hi)`:

    - **Outputs:** `numBad` (count outside `[lo, hi]`), `cleaned`
      (bad readings replaced by the mean of the in-range ones),
      `spread` (`max(cleaned) - min(cleaned)`)
    - If `lo` is not less than `hi`, stop with `error('Invalid
      range.')`
    - No loops; include a help comment block
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ Answer

    ```matlab
    function [numBad, cleaned, spread] = ...
             cleanTemps(temps, lo, hi)
    % CLEANTEMPS Replace out-of-range readings.
    %   temps: row vector. lo, hi: range bounds.
    %   numBad: count outside [lo, hi].
    %   cleaned: bad values replaced by good mean.
    %   spread: max(cleaned) - min(cleaned).

        if lo >= hi
            error('Invalid range.')
        end
        bad = temps < lo | temps > hi;
        numBad = sum(bad);
        cleaned = temps;
        cleaned(bad) = mean(temps(~bad));
        spread = max(cleaned) - min(cleaned);
    end
    ```

    💡 `mean(temps(~bad))` has to run *before* `cleaned` gets
    overwritten -- averaging the already-replaced values instead
    of the original good ones is an easy, order-dependent bug.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 10: File I/O (Part A)

    `flow.csv` has 2 header lines, then columns time (s), flow
    rate (L/min), pressure (kPa). Read it into `time`, `flow`,
    `pressure`; compute `avgP`; print, with one decimal place:

    ```
    Average pressure: 101.3 kPa (60 samples)
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ Answer

    ```matlab
    data = readmatrix('flow.csv', ...
                       'NumHeaderLines', 2);

    time = data(:, 1);
    flow = data(:, 2);
    pressure = data(:, 3);
    avgP = mean(pressure);
    fprintf('Average pressure: %.1f kPa (%d samples)\\n', ...
            avgP, length(pressure))
    ```

    💡 Miscounting the header (`'NumHeaderLines', 1` instead of
    `2`) is the single most common mistake here -- it silently
    pulls a text row into the numeric data as `NaN`.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 10: File I/O (Part B)

    `lab_log.txt` already exists. **Append** two lines to it
    (don't erase what's there) reporting the run and the peak
    flow rate (2 decimals). Then save only `time` and `pressure`
    to `flow.mat`.

    ```
    Run: flow.csv
    Peak flow: 12.47 L/min
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ Answer

    ```matlab
    fid = fopen('lab_log.txt', 'a');
    fprintf(fid, 'Run: flow.csv\\n');
    fprintf(fid, 'Peak flow: %.2f L/min\\n', max(flow));
    fclose(fid);

    save('flow.mat', 'time', 'pressure')
    ```

    💡 `'a'` (append) is the whole point here -- opening with
    `'w'` by mistake would silently erase the log's existing
    contents first. And naming `time`/`pressure` explicitly in
    `save` leaves `flow` and `data` out of the `.mat` file.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Problem 11: Matrix Manipulation

    ```matlab
    M = [6, 15, 22, 3;
         27, 8, 13, 19;
         4, 31, 10, 17;
         12, 24, 5, 29];
    ```

    Four tasks below, each working on this (or any) 4x4 matrix.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 11 (a)

    Create a row vector `colMin` holding the smallest value in
    each column of `M`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    colMin = min(M);   % [4 8 5 3]
    ```

    `min`'s column-wise default is exactly what "each column"
    asks for -- no dimension argument needed.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 11 (b)

    Create a new matrix `swapped`, a copy of `M` with its first
    and last columns exchanged. `M` itself must not change.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    swapped = M(:, [4, 2, 3, 1]);
    ```

    A vector of column indices in the order you want them,
    reading every row -- column 4 first, then 2 and 3 unchanged,
    then column 1 last. `M` is only read here, never assigned to,
    so it's untouched.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 11 (c)

    Create `M2`, a copy of `M` in which every element less than
    the average of *all* elements of `M` is replaced by 0. `M`
    itself must not change.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    M2 = M;
    M2(M2 < mean(M(:))) = 0;   % mean is 15.3125
    ```

    `mean(M(:))` flattens the whole matrix first, for one overall
    average -- `mean(M)` alone would give four column averages
    instead. Copying to `M2` *before* modifying is what keeps `M`
    safe.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Problem 11 (d)

    Create a column vector `numBig` where each element is how
    many elements of the corresponding row of `M` are greater
    than 15.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```matlab
    numBig = sum(M > 15, 2);   % [1; 2; 2; 2]
    ```

    `M > 15` is a logical matrix; summing along dimension 2 counts
    `true`s **row by row** -- "per row" is the signal to override
    the column-wise default explicitly.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Additional Review

    A few skills the practice exam doesn't fully drill on its own.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## What's Covered
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    - **The `max(mat, 2)` trap** — a dimension argument needs the
      empty-bracket placeholder
    - **Implicit expansion that works** — when a mismatched shape
      broadcasts instead of erroring
    - **No `.+`/`.-`** — those dotted operators don't exist
    - **Row vector times row vector** — why it errors, and the
      transpose fix
    - **Logical indexing's shape** — always a column, no matter the
      source matrix
    - **Plot order and indexing gotchas** — `savefig` before `show`;
      subplots are 1-based
    - **Histogram choices** — picking it for distribution shape, and
      outlining its bars
    - **Compound logical conditions** — `&` on a whole condition,
      never `&&`
    - **Corner indexing** — picking entries in both dimensions at once
    - **`load()`'s two faces** — a struct vs. ordinary workspace
      variables
    - **Local functions are file-private** — invisible outside their
      own file
    - **`help` shows the comment block** — not the code underneath it
    - **`diff()`** — consecutive differences, one fewer element
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## The `max(mat, 2)` Trap

    ```matlab
    mat = [3, 8, 2; 9, 1, 6];
    max(mat, 2)
    max(mat, [], 2)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `[3 8 2; 9 2 6]`, then `[8; 9]`

    `max(mat, 2)` has **no dimension in it at all** — `2` here is
    just a second array, compared elementwise against `mat` (so
    only the `1`, which is less than `2`, changes). Getting the max
    of each *row* means passing `[]` as a placeholder second
    argument first: `max(mat, [], 2)`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Implicit Expansion That Works

    ```matlab
    P = [1, 2, 3; 4, 5, 6];
    P + [100; 200]
    ```

    Compare this with Problem 3(b) above, where `N + [1; 2]`
    errored.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `[101 102 103; 204 205 206]`

    This time the column vector's length (2) matches `P`'s **row
    count** (2) — so implicit expansion adds `100` across every
    entry of row 1 and `200` across every entry of row 2. The
    earlier error wasn't about columns vs. rows in general, it was
    specifically that the row counts didn't match.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## No `.+`/`.-`

    ```matlab
    [1, 2, 3] .+ [1, 1, 1]
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `ERROR`

    There's no such operator as `.+` or `.-` in MATLAB. The dot
    only exists to distinguish element-wise from matrix versions
    of `*`, `/`, and `^` — plain `+` and `-` are *already*
    element-wise, so there's nothing for a dotted version to do
    differently.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Row Vector Times Row Vector

    ```matlab
    [2, 3, 4] * [1, 1, 1]
    [2, 3, 4] * [1, 1, 1]'
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `ERROR`, then `9`

    Two 1x3 row vectors: the inner dimensions are 3 and 1 -- they
    don't match, so the first line errors. Transposing the second
    vector into a 3x1 column fixes the shapes (1x3 times 3x1), and
    the result is the familiar weighted-sum dot product:
    `2+3+4 = 9`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Logical Indexing's Shape

    ```matlab
    g = [5, 12, 3; 8, 1, 15];
    g(g > 7)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `[8; 12; 15]`

    Logical indexing always returns a **column vector**, no matter
    the shape of the matrix it's drawn from -- here it reads `g`
    column by column (`5, 8, 12, 1, 3, 15`) and keeps only the
    entries over 7, in that order.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Plot Order and Indexing Gotchas

    - Calling `plt.savefig()` *after* `plt.show()` can save a
      blank image -- some backends clear the figure once it's been
      shown
    - `subplot(2, 2, 0)` is invalid in both MATLAB and matplotlib
      -- panel numbering starts at **1**, not 0
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Takeaway

    Save a figure *before* showing it, not after. And subplot
    indices are always 1-based -- the first panel of any grid is
    index 1, never 0.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Histogram Choices

    200 resistor readings, and you want to see how their values
    are spread out -- which plot, and how do you outline the bars?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ### ✅ Answer

    A **histogram** -- it's built to show the distribution of one
    set of numeric values, not a relationship between two
    variables (that's what a scatter plot is for).

    ```python
    plt.hist(data, bins=15, edgecolor='black')
    ```

    `edgecolor` outlines each bar so adjacent bars of similar
    height stay visually distinct.
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 22](https://BU-EK125.github.io/EK125/class/Class22.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Compound Logical Conditions

    ```matlab
    r = [15, 22, 8; 30, 5, 18];
    r(r >= 10 & r <= 20) = 0;
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `r = [0 22 8; 30 5 0]`

    `15` and `18` fall between 10 and 20 (inclusive), so both
    become `0`; `22`, `8`, `30`, and `5` don't. The key piece is
    `&`, not `&&` -- `&&` only works between two single values, and
    errors (or misbehaves) on a whole array of comparisons like
    this one.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Corner Indexing

    ```matlab
    s = [1, 2, 3; 4, 5, 6; 7, 8, 9];
    corners = s([1 end], [1 end]);
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `corners = [1 3; 7 9]`

    A 2-element index vector in *both* spots at once -- rows 1 and
    end (3), columns 1 and end (3) -- pulls out all four corners
    in one indexing expression, still in `s`'s own row/column
    order.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 23](https://BU-EK125.github.io/EK125/class/Class23.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## `load()`'s Two Faces

    ```matlab
    save('data.mat', 'x', 'y');
    clear
    load('data.mat');      % line 1
    s = load('data.mat');  % line 2
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    Line 1, with no output variable, brings `x` and `y` directly
    into the workspace as ordinary variables. Line 2 instead
    captures `load`'s return value in `s` -- and that return value
    is always a **struct**, with `x` and `y` as fields (`s.x`,
    `s.y`), not loose variables.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## Local Functions Are File-Private

    ```matlab
    % mainCalc.m
    function out = mainCalc(x)
        out = helper(x) + 1;
    end

    function y = helper(x)
        y = x * 2;
    end
    ```

    From a *different* script, what happens when you call
    `helper(5)` directly?
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: an "undefined function" error

    `helper` is a local function, defined below `mainCalc` in the
    same file -- it's only visible to code *inside* `mainCalc.m`.
    Calling `mainCalc(5)` from anywhere works fine (it uses
    `helper` internally), but calling `helper` directly from a
    different script fails, because local functions never become
    part of MATLAB's regular, file-wide function namespace.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## `help` Shows the Comment Block

    ```matlab
    function y = triple(x)
    % TRIPLE Multiply input by 3.
    %   y = triple(x)
        y = 3 * x;
    end
    ```

    What does `help triple` print in the Command Window?
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer

    ```
    TRIPLE Multiply input by 3.
       y = triple(x)
    ```

    `help` prints the comment lines directly beneath the function
    header -- not the code itself, and not anything above the
    header either. That makes the comment block double as both
    documentation and the help text a user sees.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('''
    ## `diff()`: Consecutive Differences

    ```matlab
    z = [10, 13, 9, 9, 20];
    diff(z)
    ```
    ''')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### ✅ Answer: `[3 -4 0 11]`

    Each entry is one element minus the one before it:
    `13-10=3`, `9-13=-4`, `9-9=0`, `20-9=11`. The result always has
    **one fewer** element than the original vector -- there's no
    "difference" defined for the very first entry.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    📖 [Review: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Nice Work

    A few cross-cutting habits that showed up again and again:

    - **Know your defaults cold**: MATLAB's reductions (`sum`,
      `min`, `max`, `sort`...) default to column-wise -- pass a
      dimension explicitly the moment a question asks for rows or
      "the whole matrix" instead.
    - **The dot is a decision, not decoration**: `.*`/`.^` for
      element-wise, plain `*`/`^` for matrix math -- know which one
      a problem is actually asking for.
    - **Copy before you clobber**: `M2 = M;` before modifying `M2`
      is what keeps the original safe, in a script or a function.
    - **Trace in order**: later lines see earlier lines' effects --
      pull out what you need (like `B` in Problem 4) before the
      matrix underneath it changes.
    - **Match the output format exactly** -- decimal places, labels,
      and newlines all count, even with correct logic underneath.

    Good luck!
    """)
    return


if __name__ == "__main__":
    app.run()
