
# PROJECT DOCUMENTATION

## 1. Introduction
Automated UI/UX Visual Testing System is designed
to identify visual changes in website interfaces.

## 2. Problem Statement
Manual checking of website appearance can take
time and may miss small visual differences.

## 3. Objectives
- Automate screenshot comparison.
- Detect visual changes.
- Calculate changed pixel percentage.
- Generate testing reports.

## 4. Existing System
Traditional visual testing often relies on manual
inspection of website screenshots.

## 5. Proposed System
The proposed system uses Python image processing
to compare baseline and current screenshots.

## 6. System Modules
1. Website creation.
2. Baseline screenshot capture.
3. Current screenshot capture.
4. Image comparison.
5. Difference detection.
6. HTML report generation.

## 7. Implementation
Playwright is used for browser screenshot capture.
Pillow and NumPy are used for image comparison.
HTML is used to present the testing report.

## 8. Result
The system successfully detected visual changes
between the original navy-blue website and the
modified purple website.

## 9. Limitations
The current implementation compares screenshots
at matching viewport dimensions. Dynamic content,
font rendering and layout shifts may also affect
comparison results.

## 10. Conclusion
The project demonstrates automated visual
regression testing using Python and browser
automation.
