# C++ CSV Analysis Utility

This is a small C++17 console program that reads the project's CSV data and prints:

- Number of student records
- Average daily screen time
- Average daily internet usage
- Number of students by platform
- Number of students by device

Compile and run it from the project root so the relative CSV path works.

With MinGW:

\`\`\`powershell
g++ -std=c++17 -Wall -Wextra .\\cpp\\usage_analysis.cpp -o .\\cpp\\usage_analysis.exe
.\\cpp\\usage_analysis.exe
\`\`\`

With the Visual Studio Developer Command Prompt:

\`\`\`powershell
cl /EHsc /std:c++17 /Fe:.\cpp\usage_analysis.exe .\cpp\usage_analysis.cpp
.\cpp\usage_analysis.exe
\`\`\`
