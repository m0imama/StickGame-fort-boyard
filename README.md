# StickGame-fort-boyard
Author: moimama

> *Note from Minheur2000, please take care of it.*
> 
> The actual [requirements.txt](requirements.txt) file contains an entry for windows and an entry for Linux. On Windows, please execute `pip freeze` in your console (while your `.venv` is loaded) and get the current version of `pygame` : you can then add it to the requirements.
> 
> This is required because the `pygame` module on Linux requires unexisting wheel things, and `pygame-ce` patches it. It doesn't change how we import the lib or anything.

## Manual installation
You need to clone the repo :
```bash
# Lastest commit - NOT RECOMMENDED
git clone https://github.com/m0imama/StickGame-fort-boyard.git
# clone a tag : replace <version> with the tag (e.g. 1.0)
git clone --branch <version> --single-branch https://github.com/m0imama/StickGame-fort-boyard.git
cd StickGame-fort-boyard
```
Create the `venv` :
```bash
python -m venv .venv
```
Enter the `venv` :
```bash
# Linux
source .venv/bin/activate
```
```powershell
# WindowsPowershell
.venv\Scripts\Activate.psl
```
```cmd
REM Windows cmd (recommended for windows)
.venv\Scripts\activate.bat
```
Your terminal should display `(.venv)'` at the start of the line.

Load the requirements :
```bash
pip install -r requirements.txt
```
To run the app, do :
```bash
python main.py
```
