# aimlise

Browse 14 AI and machine learning lab programs from the command line.
Node.js is enough to view the Python source.

## Install from a local archive

    npm install -g ./aimlise-1.0.0.tgz
    aiml list
    aiml 2

Use a number from 1 to 14 to print the corresponding program. For example,
`aiml 2` prints the A* search implementation. To use a source checkout
directly, run `node cli.js list` or `node cli.js 2`.

The CLI only prints source. Running the examples separately requires Python
and the libraries imported by each script. Some examples download datasets.
Program 6 expects `training_data.csv` and program 9 expects `BostonHousing.csv`
and `auto-mpg.csv`. These files are not bundled.
