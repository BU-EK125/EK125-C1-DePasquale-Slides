import marimo

__generated_with = "0.25.0"
app = marimo.App(
    html_head_file="../../colab_button.html",
    width="full",
    layout_file="layouts/Class24.slides.json",
    css_file="custom.css",
)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Vector and Matrix Operations in MATLAB

    ### Class 24

    📖 [Full reading: Class 24](https://BU-EK125.github.io/EK125/class/Class24.html)
    📋 [Group Practice: Class 24](https://BU-EK125.github.io/EK125/gpps/Class24_GPP.html)

    *Curious how these slides work? They're built with
    [marimo](https://marimo.io), a Python notebook that runs live,
    right in your browser.*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Scalar Operations
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    A scalar operation applies to **every element** of an array at
    once.

    ```matlab
    vec = 1:0.5:3;
    vec * 2        % 2  3  4  5  6
    newv = vec + 5 % 6  6.5  7  7.5  8
    ```

    ```python
    vec = np.arange(1, 3.5, 0.5)
    vec * 2        # [2. 3. 4. 5. 6.]
    newv = vec + 5 # [6. 6.5 7. 7.5 8.]
    ```

    Identical idea in both languages -- this is exactly NumPy's
    broadcasting of a scalar, nothing new to learn here. Works on
    matrices the same way: `mat / 2` divides every element.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Array Operations
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Two arrays have **compatible sizes** if each dimension matches
    or one of them is 1. Same-size arrays combine element by
    element:

    ```matlab
    vec1 = [2 11 33 5];
    vec2 = linspace(3, 9, 4);   % 3  5  7  9
    vec1 + vec2                  % 5  16  40  14
    ```

    ```python
    vec1 = np.array([2, 11, 33, 5])
    vec2 = np.linspace(3, 9, 4)
    vec1 + vec2                  # [ 5. 16. 40. 14.]
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Compatible-but-different sizes: implicit expansion

    MATLAB "expands" a smaller array to match a bigger one when
    their sizes are compatible -- adding a 1x3 row to a 2x3 matrix
    adds that row to *every* row:

    ```matlab
    mat = [1 2 3; 4 5 6];
    mat + [10 20 30]
    %     11  22  33
    %     14  25  36
    ```

    ```python
    mat = np.array([[1, 2, 3], [4, 5, 6]])
    mat + np.array([10, 20, 30])
    # [[11 22 33]
    #  [14 25 36]]
    ```

    This is exactly NumPy's own **broadcasting** rule -- not a
    MATLAB-only trick. A 1x3 row plus a 2x1 column likewise expands
    *both* sides into a 2x3 result, in both languages.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Array Multiplication Operators

    Any multiplication-based array operator needs a **dot** in
    front: `.^`, `.*`, `./`, `.\\` (element-wise power, multiply,
    right-divide, left-divide).

    ```matlab
    mata = [1 3; 2 1];
    matb = [4 2; 1 5];
    mata .* matb
    %   4   6
    %   2   5
    ```

    ```python
    mata = np.array([[1, 3], [2, 1]])
    matb = np.array([[4, 2], [1, 5]])
    mata * matb
    # [[4 6]
    #  [2 5]]
    ```

    **Watch the asymmetry:** NumPy's plain `*` is *already*
    element-wise -- no dot needed, because NumPy has no competing
    "matrix multiply" meaning for `*`. MATLAB needs the dot
    specifically to distinguish this from its own plain `*`, which
    means something completely different (next slide).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Array vs. Matrix Operations

    MATLAB has two parallel sets of arithmetic: **array operations**
    (element-by-element, the `.` versions) and **matrix operations**
    (linear algebra rules, no dot). Addition and subtraction are
    identical either way, which is why `.+` and `.-` don't exist --
    only the multiplication family needs the dot to disambiguate.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Matrix Multiplication
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    A **weighted sum** scales numbers, then adds them -- like a
    final grade from 50% test + 40% homework + 10% quiz scores.

    - **Matrix times vector:** the weighted sum of each *row* of the
      matrix -- one grade per student, if each row is a student's
      scores
    - **Matrix times matrix:** the left matrix multiplied by each
      *column* of the right one. Order matters: `A*B != B*A`
    - **Dimensions:** the first matrix's column count must equal the
      second's row count -- the **inner dimensions** must agree, and
      the result takes the **outer dimensions**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    matc = mata * matb
    %   7   17
    %   9    9
    ```

    ```python
    matc = mata @ matb
    # [[ 7 17]
    #  [ 9  9]]
    ```

    **The mirror image of the last slide's gotcha:** MATLAB's plain
    `*` on two matrices is *always* true matrix multiplication.
    NumPy's `*` is *always* element-wise -- for the matrix product
    you need `@` (or `np.matmul`). Same two operators, opposite
    defaults, in the two languages.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Logical Operators
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Comparisons on arrays produce a **logical array**, element by
    element -- feeding straight back into the logical indexing from
    last class.

    ```matlab
    vec = randi([1,20], 1, 5);   % e.g. 16 15 8 14 4
    isless10 = vec < 10          % 0 0 1 0 1
    vec(isless10)                % 8  4
    isequal(vec, vec)            % 1
    ```

    ```python
    vec = np.random.randint(1, 21, 5)
    isless10 = vec < 10
    vec[isless10]
    np.array_equal(vec, vec)     # True
    ```

    `vec == vec` gives you a logical array of all `1`s; `isequal`
    collapses that down to one true/false answer -- the same
    distinction as NumPy's `arr == arr` vs. `np.array_equal`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Arrays as Function Arguments
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Pass a whole array to a function and it evaluates every element,
    returning an array of the same shape:

    ```matlab
    myvec = -3:2;
    abs(myvec)       % 3  2  1  0  1  2

    x = linspace(-2*pi, 2*pi, 6);
    y = sin(x)
    ```

    ```python
    myvec = np.arange(-3, 3)
    np.abs(myvec)    # [3 2 1 0 1 2]

    x = np.linspace(-2*np.pi, 2*np.pi, 6)
    y = np.sin(x)
    ```

    Exact match -- `abs`, `sqrt`, `sin`, and friends are already
    vectorized **ufuncs** in NumPy, the same one-line-per-array idea
    MATLAB uses everywhere.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Functions that Change Array Dimensions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### reshape

    ```matlab
    ranmat = [9 16 14 17; 19 20 1 19];
    reshape(ranmat, 4, 2)
    %    9   14
    %   19    1
    %   16   17
    %   20   19
    ```

    ```python
    ranmat = np.array(
        [[9, 16, 14, 17], [19, 20, 1, 19]]
    )
    ranmat.reshape(4, 2, order='F')
    # [[ 9 14]
    #  [19  1]
    #  [16 17]
    #  [20 19]]
    ```

    Same column-major gotcha from last class: match MATLAB with
    `order='F'`, or get a very different (but valid) arrangement
    with NumPy's row-major default.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### rot90 and the Flip Functions

    ```matlab
    rot90(ranmat)       % rotates counterclockwise
    fliplr(vec)         % flips left-to-right
    flipud(cvec)        % flips up-to-down
    flip(x)             % auto-picks the direction
    ```

    ```python
    np.rot90(ranmat)    # same default direction
    np.fliplr(vec)
    np.flipud(cvec)
    np.flip(x)
    ```

    All four match NumPy's functions of the same shape, one-to-one
    -- `flipud` on a row vector (only one row) returns it unchanged,
    same logic as `np.flipud` there.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Replication Functions

    ```matlab
    mymat = [1 2; 3 4];
    repmat(mymat, 2, 3)    % tiles 2x3 times
    repelem(mymat, 2, 3)   % repeats elements 2x3
    ```

    ```python
    mymat = np.array([[1, 2], [3, 4]])
    np.tile(mymat, (2, 3))     # repmat
    np.repeat(
        np.repeat(mymat, 2, axis=0), 3, axis=1
    )   # repelem
    ```

    `repelem`'s two counts need two separate `np.repeat` calls (one
    per axis) in NumPy -- there's no single function that repeats
    elements along both dimensions in one step.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Array Functions and Statistical Functions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    | MATLAB | NumPy |
    |---|---|
    | `min`, `max` | `np.min`, `np.max` |
    | `mean`, `median` | `np.mean`, `np.median` |
    | `mode` | `scipy.stats.mode` (no NumPy builtin) |
    | `std`, `var` | `np.std`, `np.var` |
    | `sum` | `np.sum` |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Statistical Functions on Matrices

    For a matrix, all of these work **column-wise by default** in
    MATLAB -- one result per column:

    ```matlab
    mat = [4 4 7 7 1; 2 6 3 8 3; 8 2 7 5 10];
    sum(mat)     % 14  12  17  20  14
    ```

    ```python
    mat = np.array([
        [4, 4, 7, 7, 1],
        [2, 6, 3, 8, 3],
        [8, 2, 7, 5, 10],
    ])
    np.sum(mat, axis=0)   # [14 12 17 20 14]
    ```

    **This is the headline gotcha of this slide:** plain
    `np.sum(mat)`, with no `axis` at all, adds up *every* element
    into one number (77 here) -- it does **not** default to
    column-wise like MATLAB's `sum(mat)` does. You must pass
    `axis=0` yourself to get MATLAB's default behavior.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Specifying Dimensions

    ```matlab
    max(mat,[],2)    % row maxima: 7  8  10
    sum(mat,2)       % row sums (dim is arg 2)
    max(max(mat))    % overall max: 10
    max(mat,[],"all")
    ```

    ```python
    np.max(mat, axis=1)   # row maxima: [ 7  8 10]
    np.sum(mat, axis=1)   # row sums
    np.max(mat)           # overall max: 10
    ```

    MATLAB's dimension numbers and NumPy's axis numbers line up
    directly once you shift for 1-based counting: dim `1` (columns,
    the default) is NumPy's `axis=0`; dim `2` (rows) is `axis=1`.

    **Watch out:** `max(mat,2)` *without* the `[]` means something
    completely different -- compare every element to the number 2
    and keep the larger. The empty `[]` placeholder is what makes
    the *next* argument mean "dimension."
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Other Similar Functions

    `prod`, `cumsum`, `cumprod`, `cummin`, `cummax` all follow the
    same column-wise-by-default rule -- and the same NumPy gotcha.

    ```matlab
    cumsum(rvec)      % running total
    cummin(mat)       % running minimum, column-wise
    ```

    ```python
    np.cumsum(rvec)
    np.minimum.accumulate(mat, axis=0)   # no cummin
    ```

    `cummin`/`cummax` have no direct NumPy name -- reach for the
    `accumulate` method on `np.minimum`/`np.maximum` instead.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### diff and sort

    ```matlab
    vec = [5 33 11 2 7];
    diff(vec)       % 28  -22  -9   5
    sort(mat)       % sorts each COLUMN
    ```

    ```python
    np.diff(vec)          # matches exactly
    np.sort(mat, axis=0)  # sorts each column
    ```

    `diff` always returns one fewer element than its input, in both
    languages. **Yet another default-axis trap:** plain `np.sort(mat)` sorts
    each *row* (NumPy's default is the *last* axis), the opposite of
    MATLAB's per-column default -- same family of gotcha as `sum`
    and `max` above, just easy to miss because `sort` still "does
    something" instead of erroring.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Square Matrices
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    mydm = diag([2 3 4])     % builds a diagonal
    diag(mydm)               % 2  3  4
    trace(mydm)              % 9
    eye(4)                   % 4x4 identity matrix
    ```

    ```python
    mydm = np.diag([2, 3, 4])   # builds or extracts
    np.diag(mydm)               # [2 3 4]
    np.trace(mydm)              # 9
    np.eye(4)
    ```

    `np.diag` mirrors MATLAB's `diag` exactly -- pass it a vector to
    build a diagonal matrix, or a matrix to pull the diagonal back
    out, same as MATLAB. `trace` is just the sum of that diagonal.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### "Is" Functions

    ```matlab
    isdiag(mydm)          % logical 1
    issymmetric(smat)     % logical 1
    ```

    NumPy has no `isdiag`/`issymmetric` builtins -- write the check
    directly:

    ```python
    # isdiag:
    np.array_equal(mydm, np.diag(np.diag(mydm)))
    # issymmetric:
    np.array_equal(smat, smat.T)
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## MATLAB Documentation: Your Best Resource
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    - **Array vs. matrix operations**: the `.*`/`.^`/`./` family vs.
      plain `*`/`^`/`/`
    - **Reshaping and rearranging**: `reshape`, `rot90`, `fliplr`,
      `flipud`, `flip`, `repmat`, `repelem`
    - **Statistics**: `min`, `max`, `mean`, `median`, `std`, `var`,
      `sum`, `prod`, `cumsum`, `sort` -- every one takes an optional
      dimension argument
    - **Square matrices**: `diag`, `trace`, `eye`, `isdiag`,
      `issymmetric`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Key Takeaways
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    - Scalar operations and NumPy-style broadcasting are the same
      idea in both languages -- nothing new there
    - The dot (`.*`, `./`, `.^`) means "element-wise" in MATLAB;
      NumPy's plain operators are *already* element-wise, so its `*`
      and MATLAB's `.*` are the actual matches
    - Plain `*` on two matrices means opposite things: always matrix
      multiplication in MATLAB, always element-wise in NumPy (use
      `@` there instead)
    - **The single biggest gotcha this class:** MATLAB's stat and
      reduction functions default to column-wise; NumPy's default to
      the *whole array* (`sum`, `prod`, `max`...) or the *last axis*
      (`sort`) -- always pass `axis=0` to match MATLAB's default
    - `diag`, `trace`, and `eye` translate directly; `isdiag` and
      `issymmetric` need to be written out by hand in NumPy
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Looking Ahead to Class 25
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Next class moves from calculating with arrays to organizing real
    MATLAB projects -- scripts, documentation, and file I/O, the
    MATLAB counterpart to the Python file-handling you already know
    from Class 14.
    """)
    return


if __name__ == "__main__":
    app.run()
