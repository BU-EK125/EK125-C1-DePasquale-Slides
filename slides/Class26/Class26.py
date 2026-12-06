import marimo

__generated_with = "0.25.0"
app = marimo.App(
    html_head_file="../../colab_button.html",
    width="full",
    layout_file="layouts/Class26.slides.json",
    css_file="custom.css",
)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # User Functions and Modular Programming in MATLAB

    ### Class 26

    📖 [Full reading: Class 26](https://BU-EK125.github.io/EK125/class/Class26.html)
    📋 [Group Practice: Class 26](https://BU-EK125.github.io/EK125/gpps/Class26_GPP.html)

    *Curious how these slides work? They're built with
    [marimo](https://marimo.io), a Python notebook that runs live,
    right in your browser.*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Picking Up the Thread
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Last class was about organizing *files*. This class is about
    organizing *code* -- writing your own MATLAB functions, the
    MATLAB counterpart to the user-defined functions you already
    know from Class 13.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## MATLAB Function Syntax
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    In Python, a function lives inside a script or module. In
    MATLAB, each function typically lives in **its own file**,
    named to match:

    ```matlab
    function [out1, out2] = functionName(in1, in2)
    % FUNCTIONNAME Brief description
    %   Inputs: in1, in2
    %   Outputs: out1, out2

        out1 = ...;
        out2 = ...;
    end
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Key Differences from Python

    - The `function` keyword starts the definition, `end` closes
      it -- Python uses indentation alone for both
    - Outputs are named in **square brackets to the left** of `=`,
      before the function even runs -- Python just uses `return`
      inside the body
    - The function name **must match its filename** exactly
      (`calculateArea.m` must contain `function calculateArea`)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Viewing and Getting Help

    ```matlab
    type calculateCircleArea   % shows the code
    help calculateCircleArea   % shows the header
    ```

    `help` displays the comment block right after the function
    header -- the same role as a Python docstring shown by
    `help()`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Single-Output Functions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    One return value -- drop the square brackets:

    ```matlab
    function area = calculateCircleArea(radius)
    % CALCULATECIRCLEAREA Area from radius
        area = pi * radius^2;
    end
    ```

    Saved as `calculateCircleArea.m`. **The output variable must be
    assigned somewhere in the body** -- that assignment is what
    actually returns the value, there's no separate `return x`
    statement.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## No-Output Functions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    No outputs in the header, no `=` -- just an action, like
    printing or plotting:

    ```matlab
    function displayGreeting(name)
    % DISPLAYGREETING Prints a greeting
        fprintf('Hello, %s!\\n', name);
    end
    ```

    ```matlab
    displayGreeting('Alice');      % correct
    x = displayGreeting('Alice');  % ERROR
    ```

    Unlike Python, where every function returns `None` by default
    and can still sit on the right of `=`, a MATLAB function with
    **no declared outputs cannot be used in an expression at all**.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Multiple Outputs
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    function [mval, sval, mxval] = analyzeData(data)
        mval = mean(data);
        sval = std(data);
        mxval = max(data);
    end
    ```

    ```matlab
    [m, s, mx] = analyzeData(mydata);  % all three
    [m, s] = analyzeData(mydata);  % first two
    result = analyzeData(mydata);      % just mval
    ```

    Same unpacking idea as Python's `a, b, c = f(...)` -- but
    capturing fewer variables than MATLAB returns silently keeps
    only the **leading** outputs, it isn't an error the way a
    Python tuple-unpacking mismatch would be.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Variable Scope in MATLAB
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Local Variables

    Exactly the LEGB rule from Class 14: a variable created inside
    a MATLAB function is **local** to it. A `sum_val` inside a
    function never touches a `sum_val` in the calling script.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Pass by Value

    **The headline gotcha this class.** Class 13's "Mutable
    Arguments" slide showed that modifying a Python list or NumPy
    array *in place* inside a function changes the original too.
    MATLAB does not work that way -- every function gets a
    **copy**, full stop:

    ```matlab
    function modifyVector(vec)
        vec(1) = 999;   % local copy only
    end

    myData = [1, 2, 3, 4, 5];
    modifyVector(myData);
    disp(myData);          % still [1, 2, 3, 4, 5]
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    To get a changed array back out, **return it** like any other
    output:

    ```matlab
    function vec = modifyVector(vec)
        vec(1) = 999;
    end

    myData = modifyVector(myData);   % now updated
    ```

    In Python, in-place index assignment on a NumPy array you were
    handed *does* persist after the call -- the exact opposite
    default. MATLAB's copy-on-write means there's no equivalent
    trap to watch for, but also no shortcut: changed data always
    has to come back through an output.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Global Variables

    MATLAB supports `global`, declared in both the function and the
    script -- same mechanism as Class 14's `global` keyword, and
    just as discouraged there: prefer passing data through
    arguments and return values instead.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Organizing Code with Functions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### One Function Per File: Primary Functions

    Each `.m` file has one **primary function**, matching the
    filename -- the only one callable from outside the file:

    ```matlab
    % File: processTemp.m
    function [tempC, tempK] = processTemp(tempF)
        tempC = (tempF - 32) * 5/9;
        tempK = tempC + 273.15;
    end
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Local Functions: Helpers

    Extra functions below the primary one, in the **same file** --
    callable only from within it, like helper functions defined
    alongside `main()` in a Python module:

    ```matlab
    % File: analyzeStudentGrades.m
    function report = analyzeStudentGrades(grades)
        avg = calculateAverage(grades);
        letter = assignLetterGrade(avg);
        report = sprintf('%.2f, %s', avg, letter);
    end

    function avg = calculateAverage(scores)
        avg = mean(scores);
    end

    function letter = assignLetterGrade(numGrade)
        if numGrade >= 90
            letter = 'A';
        else
            letter = 'B';   % (abbreviated)
        end
    end
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Best Practices for Modular Design
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    - **Single responsibility** -- one function, one job; split up
      anything you'd describe with "and"
    - **Meaningful names** -- `calculateVolume`, not `vol`
    - **Document the header** -- purpose, inputs, outputs,
      readable back via `help`
    - **Validate inputs** -- `error('message')` on bad input,
      rather than letting it fail somewhere downstream
    - **Keep functions short** -- past ~50 lines, consider breaking
      it up
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    function area = rectArea(rectLength, rectWidth)
    % (avoid naming a variable "length" -- it hides
    %  MATLAB's own length() function)
        if rectLength <= 0 || rectWidth <= 0
            error('must be positive');
        end
        area = rectLength * rectWidth;
    end
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Common Pitfalls to Avoid
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    1. **Forgetting to assign an output** -- an output variable
       never assigned is never returned
    2. **Filename mismatch** -- the file and primary function name
       must match exactly
    3. **Expecting pass-by-value to update your data** -- return it
       instead
    4. **Overusing globals** -- pass data through arguments instead
    5. **Functions that do too much** -- split by responsibility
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
    - **Function syntax**: `function`, square-bracket outputs,
      `end`
    - **Introspection**: `type`, `help`
    - **Validation**: `error`
    - **Scope**: `global`, pass-by-value semantics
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
    - A MATLAB function's outputs are declared up front in square
      brackets; Python's are declared with `return` in the body
    - A function with **no declared outputs** can't be used in an
      expression at all -- not even assigned to a throwaway
      variable
    - Capturing fewer outputs than a function returns silently
      drops the rest, starting from the end -- not an error
    - **The single biggest gotcha this class:** MATLAB passes
      every argument **by value** -- in-place changes inside a
      function never reach the caller's copy, the opposite of
      Class 13's mutable-argument behavior for Python lists and
      NumPy arrays
    - One primary function per file, matching the filename; extra
      **local functions** below it are private helpers
    """)
    return


if __name__ == "__main__":
    app.run()
