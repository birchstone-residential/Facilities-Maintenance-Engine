#ifndef __input_routines__hpp__
#define __input_routines__hpp__

#include "PropertyList.hpp"
#include "helper_functions.hpp"
#include "rapidcsv.h"
#include "dictionaries.hpp"

// Read "Box Score - Availability.csv" and inject into PropertyList
void injectBoxScore_Availability(PropertyList& propList) noexcept(false)
{
    PRINT_FUNCTION_START();

    static const std::string FILENAME = "data/" + sExportDate + "/clean/Box Score - Availability.csv";

    // Load the CSV file into a rapidcsv::Document
    rapidcsv::Document doc(FILENAME);

    // Get the number of rows (excluding the header)
    int numRows = doc.GetRowCount();

    // Create a vector of Availability structs to store the results
    std::vector<BoxScore_Availability> vect;

    // Loop through each row and extract the data
    for (int i = 0; i < numRows; i++)
    {
        BoxScore_Availability data;

        data.__property_                 = doc.GetCell<std::string>("Property", i);
        data.__exposure_                 = doc.GetCell<float>("Exposure", i);

        vect.push_back(data);
    }

    // Inject the vector into the PropertyList by matching the property name
    for (auto &item: vect)
        for (auto &prop: propList())
            if (item.__property_ == prop.__entrata_name_)
                prop.__box_score_availability_ = item;

    // Print the number of "items" (rows of data) processed
    PRINT_NUM_ITEMS_PROCESSED(vect.size());

    sNumRowsProcessed += vect.size();

    PRINT_FUNCTION_STOP();
}

// Read "Box Score - Make Ready Status.csv" and inject into PropertyList
void injectBoxScore_MakeReadyStatus(PropertyList& propList) noexcept(false)
{
    PRINT_FUNCTION_START();

    static const std::string FILENAME = "data/" + sExportDate + "/clean/Box Score - Make Ready Status.csv";

    // Load the CSV file into a rapidcsv::Document
    rapidcsv::Document doc(FILENAME);

    // Get the number of rows (excluding the header)
    int numRows = doc.GetRowCount();

    // Create a vector of Availability structs to store the results
    std::vector<BoxScore_MakeReadyStatus> vect;

    // Loop through each row and extract the data
    for (int i = 0; i < numRows; i++)
    {
        BoxScore_MakeReadyStatus data;

        data.__property_        = doc.GetCell<std::string>("Property", i);
        data.__status_          = doc.GetCell<std::string>("Status", i);
        data.__vacant_rented_   = doc.GetCell<int>("Vacant Rented", i);
        data.__vacant_unrented_ = doc.GetCell<int>("Vacant Unrented", i);
        data.__total_vacant_    = doc.GetCell<int>("Total Vacant", i);
        data.__percent_         = doc.GetCell<float>("%", i);

        vect.push_back(data);
    }

    // Inject the vector into the PropertyList by matching the property name
    for (auto &item: vect)
        for (auto &prop: propList())
            if (item.__property_ == prop.__entrata_name_)
                prop.__box_score_make_ready_status_.push_back(item);

    // Print the number of "items" (rows of data) processed
    PRINT_NUM_ITEMS_PROCESSED(vect.size());

    sNumRowsProcessed += vect.size();

    PRINT_FUNCTION_STOP();
}

#endif // __input_routines__hpp__