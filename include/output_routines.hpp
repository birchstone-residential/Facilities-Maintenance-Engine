#ifndef __output_routines__hpp__
#define __output_routines__hpp__

#include "PropertyList.hpp"
#include "dictionaries.hpp"

// Utility to create output directory
void createOutputDirectory()
{
    std::string path = "data/" + sExportDate + "/bin/";
    std::cout << "~ Creating directory: \t\t (" << path << ")" << std::endl;
    fs::create_directories(path);
}

// Write "Facilities Maintenance Report.csv" to bin directory
void writeFacilitiesMaintenanceReport(PropertyList& propList) noexcept(false)
{
    static const std::string FILENAME = "data/" + sExportDate + "/bin/Facilities Maintenance Report.csv";
    std::ofstream outFS;

    outFS.open(FILENAME, std::ios::out);

    // Write header
    outFS << "Property,Date,Type,Status,%,Alert" << std::endl;

    // Write 'Make Ready Status' Data
    for (auto &prop : propList())
    {
        for (auto &entry : prop.__box_score_make_ready_status_)
        {
            if (entry.__status_ == "Ready")
            {
                outFS << prop.__name_ << ","
                    << sExportDate_Forward_Slash_Format << ","
                    << "Make Ready,"
                    << entry.__status_ << ","
                    << entry.__percent_ << ",";
                    
                if (entry.__percent_ < .5)
                    outFS << "Watchlist,";

                outFS << std::endl;
            }
        }
    }

    // Write 'Box Score - Availability' data
    for (auto &prop : propList())
    {        
        outFS << prop.__name_ 
              << "," << sExportDate_Forward_Slash_Format << ","
              << "Exposure," << "," 
              << prop.__box_score_availability_.__exposure_ << ",";

        if (prop.__box_score_availability_.__exposure_ > .1)
            outFS << "Watchlist,";   
        
        outFS << std::endl;
    }

    if ( fs::exists(FILENAME) )
    {
        sNumFilesGenerated += 1;
        PRINT_WRITE_FILE_SUCCESS_MSG(FILENAME);
    }
    else
    {   
        PRINT_WRITE_FILE_FAILURE_MSG(FILENAME);
        throw std::runtime_error("❌ Failed to generate file: " + FILENAME);
    }

    outFS.close();
}

#endif // __output_routines__hpp__