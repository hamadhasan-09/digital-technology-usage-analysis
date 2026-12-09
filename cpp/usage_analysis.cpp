#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main()
{
    std::ifstream file("data/sample_student_usage.csv");

    if (!file.is_open())
    {
        std::cout << "Could not open data/sample_student_usage.csv\n";
        return 1;
    }

    std::string line;
    std::getline(file, line);

    int recordCount = 0;
    double totalScreenTime = 0;
    double totalInternetUsage = 0;
    std::map<std::string, int> platformCounts;
    std::map<std::string, int> deviceCounts;

    while (std::getline(file, line))
    {
        if (line.empty())
            continue;

        std::stringstream row(line);
        std::string studentId;
        std::string device;
        std::string screenTimeText;
        std::string platform;
        std::string internetUsageText;

        if (!std::getline(row, studentId, ',') ||
            !std::getline(row, device, ',') ||
            !std::getline(row, screenTimeText, ',') ||
            !std::getline(row, platform, ',') ||
            !std::getline(row, internetUsageText, ','))
        {
            continue;
        }

        try
        {
            double screenTime = std::stod(screenTimeText);
            double internetUsage = std::stod(internetUsageText);

            totalScreenTime += screenTime;
            totalInternetUsage += internetUsage;
            platformCounts[platform]++;
            deviceCounts[device]++;
            recordCount++;
        }
        catch (...)
        {
            std::cout << "Skipping an invalid CSV row.\n";
        }
    }

    if (recordCount == 0)
    {
        std::cout << "No valid student records were found.\n";
        return 1;
    }

    std::cout << "=== Digital Technology Usage Analysis ===\n\n";
    std::cout << "Total student records: " << recordCount << '\n';
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Average daily screen time: "
              << totalScreenTime / recordCount << " hours\n";
    std::cout << "Average daily internet usage: "
              << totalInternetUsage / recordCount << " GB\n";

    std::cout << "\nStudents by platform:\n";
    for (const auto &item : platformCounts)
        std::cout << item.first << ": " << item.second << '\n';

    std::cout << "\nStudents by device:\n";
    for (const auto &item : deviceCounts)
        std::cout << item.first << ": " << item.second << '\n';

    return 0;
}
