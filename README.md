# Software Quality Engineering Labs

**Course:** Software Quality Engineering (SQE)  
**Student Name:** Mushtaque Ahmed  
**Registration Number:** BSE-24F-622  
**Semester:** [Add your current semester]  
**Section:** 5B  
**Department:** Software Engineering  
**Lab Instructor:** Hassan Raza

## Repository Description
This repository contains the Python and Selenium WebDriver practical work for the Software Quality Engineering course. Each lab is organized into individual task folders, with execution evidence stored separately in the corresponding `Output` folder.

## Labs Included
- **Lab 01 – Launch Browser & Navigate URLs:** browser launch, navigation, history, refresh, title and URL checks.
- **Lab 02 – Locating Web Elements:** Selenium locator strategies including ID, name, class name, tag name, link text, partial link text, CSS selector and XPath.

## Requirements
- Python 3
- Google Chrome
- Selenium WebDriver
- VS Code or another Python editor
- Internet connection for the websites used in the exercises

## Setup
From the repository root, run:

```bash
python -m pip install -r requirements.txt
```

Run an exercise from its task folder, for example:

```bash
python Lab-01/Tasks/Task-01/exercise_03_three_website_navigation.py
```

Selenium Manager normally manages the compatible browser driver automatically with current Selenium versions.

## Outputs and Screenshots
Save genuine screenshots of the running Chrome browser and terminal output in each lab's `Output/screenshots/` and `Output/results/` folders. Use the suggested filenames in each lab's output README. Do not add screenshots until the corresponding program has actually been executed.

## Notes
- The four required exercises in each lab are kept in separate task folders.
- `Supporting-Examples` contains the additional examples shown in the lab handouts; the compulsory submissions remain Exercises 3–6.
- Website layouts and element attributes can change. If a locator stops matching, inspect the current page with Chrome Developer Tools and update the locator accordingly.
