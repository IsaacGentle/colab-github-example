# Workshop 0 ? Introduction to Python and Google Colab

This public repository contains an introductory 30?45 minute scientific Python workshop for university students. The master notebook, synthetic CSV data, example plot and helper module are in `Workshop_0/`.

## Students

1. Open the notebook using the **Open in Colab** badge below.
2. In Colab, choose **File ? Save a copy in Drive**. Complete exercises in your independent Drive copy.
3. Connect to a Python runtime when prompted. Run the clearly labelled **Setup ? run this cell first** cell. It uses a nearby local checkout when one exists; otherwise, in Colab, it clones the public GitHub repository into the runtime.
4. Work through the notebook from top to bottom. If the runtime disconnects or resets, reconnect and rerun setup and the notebook cells. Saving the notebook does not save live variables or temporary runtime files.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/IsaacGentle/colab-github-example/blob/main/Workshop_0/Workshop_0.ipynb)

The GitHub repository is the master copy of the teaching materials. Each student saves their own work separately in Drive; changes in that copy do not change this repository. Students do not need a GitHub account or a local Python installation. A Google account is needed to save to Drive. When running locally, use a Python environment that already has NumPy, pandas, Matplotlib and ipywidgets installed; setup does not install packages.

## Troubleshooting

- **Setup cannot clone the repository:** check that the public GitHub repository is available and that the username and repository name in the setup cell are correct. If Colab reports an incomplete checkout, remove `/content/colab-github-example` in the Colab Files pane and rerun setup.
- **Setup uses older GitHub files:** the runtime reuses its checkout when setup is rerun. Restart the Colab runtime and run setup again to get a fresh copy.
- **File not found:** run setup from the top, check that repository files remain in their documented folders, then rerun the affected cell.
- **Import or package error:** reconnect to the runtime and rerun setup.
- **Widget missing:** confirm the runtime is connected and rerun setup and the widget cells.
- **Unexpected variable value:** restart the runtime/kernel and use Run all from the beginning.

## Lecturer: publish the repository

1. Create a public GitHub repository and upload this folder structure.
2. The setup cell's `GITHUB_USERNAME` and `REPOSITORY_NAME` select the repository; `WORKSHOP_FOLDER` selects the folder within it for that notebook. Git clones the full repository, so this setting selects the working folder and its files rather than downloading only that folder. The Colab badge and raw image URL are also configured for `IsaacGentle/colab-github-example` on the `main` branch.
3. Commit and push the files. Open the badge URL in a private or logged-out browser to check that the public notebook opens.
4. In Colab, test **File ? Save a copy in Drive**, runtime connection, the setup cell, CSV/module imports, plotting and widgets. The repository remains the master copy; students save and edit independent Drive copies.
