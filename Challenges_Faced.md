Challenges Faced During the Project
1️.Python Environment & Version Compatibility

Initially faced errors while creating and activating the virtual environment.

Tried using python3.12, but the command was not recognized.

Resolved by using:

python -m venv venv


Also had confusion deleting the environment and recreating it in the correct folder.

2️. Installing PyTorch and Whisper

Whisper installation failed because PyTorch was missing.

First PyTorch installation threw an error:

OSError: WinError 126: torch_python.dll missing

Solution: Installed the correct CPU version of PyTorch:

pip install torch==2.9.1+cpu --index-url https://download.pytorch.org/whl/cpu

3️. NumPy Import Error

After installing torch, this error appeared:

ImportError: No module named 'numpy._core._multiarray_umath'


Cause: Wrong NumPy version installed automatically during PyTorch install.

Fix: Reinstall compatible version:

pip uninstall numpy
pip install "numpy<2"

4️. MoviePy Module Import Failing

Even after installing MoviePy, running:

from moviepy.editor import VideoFileClip


kept showing:

ModuleNotFoundError: No module named 'moviepy.editor'


Multiple installation attempts didn't fix it.

Final decision:
---> Remove MoviePy from the project and instead download audio directly using yt-dlp.

5️.yt-dlp Video Link Recognition Issues

At first, unsure whether YouTube link format needed cleaning.
Tested both:

https://youtu.be/XXXXX
https://www.youtube.com/watch?v=XXXXX


→ Both worked fine.

6️. Whisper CPU Warning

During transcription, Whisper displayed:

UserWarning: FP16 not supported on CPU; using FP32 instead


Not an error — just a performance warning.

Transcription succeeded.

7️.requirements.txt Cleanup

Running:

pip freeze > requirements.txt


generated a long list including irrelevant packages.

Required cleanup to only include essential dependencies:

yt-dlp
openai-whisper
pydub
torch
numpy

8️.README.md Creation & Navigation Confusion

Attempted to execute README text in PowerShell accidentally:

3. Activate the environment:


→ PowerShell returned parsing errors, but this was user mistake — not a technical issue.

Final Outcome

Despite multiple installation errors, environment issues, dependency conflicts, and module import failures — each issue was resolved. The final working solution:

Successfully downloads YouTube videos (audio only)

Transcribes audio locally using OpenAI Whisper

Generates summary.txt

9️.Python Version Compatibility Issue (Python 3.14 vs Python 3.12)

The project was initially set up using Python 3.14, which installed successfully and worked for basic package installation.

However, during Whisper installation and runtime, several compatibility issues occurred because Python 3.14 is new and not fully supported by many machine-learning libraries yet — including Whisper and PyTorch.

Examples of issues seen:

ModuleNotFoundError: No module named 'torch'

and whisper failing to run even after installation because dependency wheels were not available for Python 3.14.

Solution:
Uninstalled / bypassed Python 3.14 for this project and installed a supported version:

---Python 3.12 (stable + Whisper compatible)

After installing Python 3.12, a new virtual environment was created:

python3.12 -m venv venv


Once activated, package installation and Whisper execution worked successfully without version errors.

New Python versions take time to receive compatible builds.

For Choosing Python 3.12 instead of 3.14 ensured:

Whisper compatibility

PyTorch support

No missing .dll issues

Smooth execution of the script

Result

After switching to Python 3.12, all further steps — installing Whisper, Torch, running the YouTube transcriber — worked correctly and the project could be completed.