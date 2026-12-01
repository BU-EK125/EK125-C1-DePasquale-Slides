import marimo

__generated_with = "0.25.0"
app = marimo.App(
    html_head_file="../../colab_button.html",
    width="full",
    layout_file="layouts/Class25.slides.json",
    css_file="custom.css",
)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # MATLAB Scripts, Documentation, and File I/O

    ### Class 25

    📖 [Full reading: Class 25](https://BU-EK125.github.io/EK125/class/Class25.html)
    📋 [Group Practice: Class 25](https://BU-EK125.github.io/EK125/gpps/Class25_GPP.html)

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
    Last class was about calculating with vectors and matrices.
    This class is about organizing a real MATLAB project around
    them -- scripts, documentation, and file I/O, the MATLAB
    counterpart to the Python file-handling you already know from
    Class 14.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## MATLAB Scripts
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    A **script** is a file of MATLAB commands that run together --
    the same idea as a Python `.py` file, saved with a `.m`
    extension instead.

    **One real difference:** a MATLAB script shares its workspace
    directly with the command window. Every variable it creates
    stays around after it finishes, and there's no
    `if __name__ == "__main__":` guard to write -- just save and
    run.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Creating and Running a Script

    **Create:** click **New Script**, or type `edit scriptname.m`
    in the command window.

    **Run**, three ways:
    - Click **Run** in the editor
    - Press **F5**
    - Type the script's name (no `.m`) in the command window
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    % data_analysis.m
    % This script analyzes temperature data

    temperatures = [72, 75, 78, 73, 71, 74, 76];
    avg_temp = mean(temperatures);
    max_temp = max(temperatures);

    fprintf('Average: %.2f\\n', avg_temp);
    fprintf('Maximum: %.2f\\n', max_temp);
    ```

    ```
    Average: 74.14
    Maximum: 78.00
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Documenting Your Code
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    MATLAB uses `%` for single-line comments -- the same role as
    Python's `#`:

    ```matlab
    % This is a comment
    x = 5;  % Inline comment
    ```

    ```python
    # This is a comment
    x = 5  # Inline comment
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Multi-Line Comments

    `%{` and `%}` wrap a block comment -- Python has no single
    matching feature, though a triple-quoted string left
    unassigned is often used the same way:

    ```matlab
    %{
    This is a multi-line comment.
    It can span several lines.
    %}
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Header Documentation and `help`

    Typing `help scriptname` displays the **first contiguous
    comment block** at the top of a file -- which is why a good
    header (purpose, author, date, inputs, outputs) makes a script
    reusable by anyone, including future you.

    ```matlab
    % ANALYZE_GRADES - Grade statistics
    %
    % Author: Your Name
    % Date: November 2026
    %
    % Inputs: grades.txt (one grade per line)
    % Outputs: Statistics printed to console
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Importing Data from Different File Types
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### CSV Files

    `readmatrix` returns plain numbers; `readtable` keeps column
    names and mixed types -- usually the better default.

    ```matlab
    data = readmatrix('grades.csv');  % numbers only

    dataTable = readtable('students.csv');
    names = dataTable.Name;  % keeps column names
    scores = dataTable.Score;
    ```

    Python has no single builtin match for a labeled table like
    this -- the `csv` module from Class 14 gives you rows of
    strings, closer to `readmatrix` than `readtable`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Excel Files

    ```matlab
    data = readmatrix('experiment.xlsx');
    dataTable = readtable(
        'experiment.xlsx', 'Sheet', 'Results'
    );

    writematrix(results, 'output.xlsx');
    writetable(T, 'output.xlsx');
    ```

    Reading/writing Excel directly is a MATLAB built-in; Python
    needs an extra library (`openpyxl` or `pandas`) to do the same
    thing -- not something this course has covered.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Image Files

    MATLAB reads an image straight into an array -- color images
    come back as a **3D array**: height x width x 3 color
    channels.

    ```matlab
    img = imread('photo.jpg');
    size(img)     % [height, width, 3] for color

    redChannel = img(:, :, 1);
    grayImg = rgb2gray(img);
    imwrite(img, 'output.png');
    ```

    Same idea as a NumPy array with shape `(height, width, 3)` --
    indexing the third axis pulls out one color channel, exactly
    like `img(:, :, 1)` here.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Saving Data for Reuse
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### `.mat` Files

    MATLAB's own native format -- fast, and preserves variable
    names and types exactly, including matrices, tables, and
    structures.

    ```matlab
    temperature = [72, 75, 78, 73];
    save('experiment_data.mat', 'temperature');

    load('experiment_data.mat');   % back in workspace
    data = load('experiment_data.mat');  % or a struct
    temp = data.temperature;
    ```

    There's no Python builtin for `.mat` files -- `scipy.io.loadmat`
    /`savemat` read and write them from outside MATLAB.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Choosing the Right Format

    | Format | Use When |
    |---|---|
    | `.mat` | Working within MATLAB |
    | `.csv` | Sharing with other programs |
    | `.xlsx` | Creating reports for non-programmers |
    | `.txt` | Full control over formatting |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Working with Directories and File Paths
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    pwd                  % current directory
    cd('Data')           % change directory
    dir('*.csv')         % list matching files
    ```

    ```python
    os.getcwd()
    os.chdir('Data')
    os.listdir()    # Class 14's os module, same idea
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Building Paths: `fullfile`

    Windows uses `\\`, Mac/Linux use `/` -- hand-written paths
    break on the other OS. `fullfile` always produces the right
    separator, exactly like Class 14's `os.path.join`.

    ```matlab
    filepath = fullfile('Data', 'experiment1.csv');
    % 'Data/experiment1.csv' on Mac/Linux
    ```

    ```python
    filepath = os.path.join('Data', 'experiment1.csv')
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Checking Before You Act

    ```matlab
    if isfile('data.csv')
        data = readmatrix('data.csv');
    end

    if ~isfolder('Results')
        mkdir('Results')
    end
    ```

    ```python
    if os.path.exists('data.csv'):
        ...

    os.makedirs('Results', exist_ok=True)
    ```

    `isfile`/`isfolder` match `os.path.exists` (checked more
    specifically); `mkdir` guarded by `isfolder` matches
    `os.makedirs(path, exist_ok=True)`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## File I/O: Reading Text Files
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    fileID = fopen('data.txt', 'r');
    line = fgetl(fileID);     % one line
    fclose(fileID);           % always close!
    ```

    ```python
    with open('data.txt', 'r') as file:
        line = file.readline()
    # File is already closed here
    ```

    MATLAB has no `with` block -- you must call `fclose` yourself,
    every time, even if an error happens first.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## File I/O: Writing Text Files
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ```matlab
    fileID = fopen('output.txt', 'w');
    fprintf(fileID, 'Temperature: %.2f\\n', temp);
    fclose(fileID);
    ```

    ```python
    with open('output.txt', 'w') as file:
        file.write(f'Temperature: {temp:.2f}\\n')
    ```

    Same `%d`/`%f`/`%s`/`\\n` format specifiers either way --
    both `fprintf` and Python's older `%`-style formatting trace
    back to C's own `printf`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### File Modes

    | Mode | Meaning | If the file doesn't exist |
    |------|---------|---------------------------|
    | `'r'` | Read | Error |
    | `'w'` | Write (overwrites) | Creates a new file |
    | `'a'` | Append | Creates a new file |

    Identical set of modes and identical behavior to Python's
    `open()` -- `'w'` still erases everything first, so reach for
    `'a'` whenever you want to add on without losing what's there.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## File Management Best Practices
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    - **Always `fclose`** every file you `fopen` -- MATLAB won't do
      it for you the way Python's `with` block does
    - **Check before you act:** `isfile`/`isfolder` before opening
      or creating, the same habit as Python's `os.path.exists`
    - **Build paths with `fullfile`**, never hand-typed `/` or `\\`
    - **Avoid spaces** in file and folder names -- use underscores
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
    - **Importing data**: `readmatrix`, `readtable`,
      `detectImportOptions`, `imread`
    - **Saving data**: `save`, `load`, `writematrix`, `writetable`,
      `imwrite`
    - **Paths and directories**: `pwd`, `cd`, `dir`, `fullfile`,
      `isfile`, `isfolder`, `mkdir`
    - **Text file I/O**: `fopen`, `fgetl`, `fprintf`, `fclose`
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
    - A MATLAB script is a `.m` file of commands that share the
      workspace directly -- no `if __name__ == "__main__":` needed
    - `%` comments and a `help`-readable header block are MATLAB's
      direct counterpart to Python's `#` comments and docstrings
    - `readtable` (not `readmatrix`) is usually the right default
      for anything that isn't pure numbers
    - `fullfile` is MATLAB's `os.path.join`; `isfile`/`isfolder`
      are its `os.path.exists`
    - **The one real gotcha:** MATLAB has no `with` block --
      `fopen` must always be paired with a matching `fclose`
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Looking Ahead to Class 26
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Next class moves from organizing files to organizing code
    itself -- writing your own MATLAB functions and building
    programs out of reusable pieces, the MATLAB counterpart to the
    user-defined functions you already know from Class 13.
    """)
    return


if __name__ == "__main__":
    app.run()
