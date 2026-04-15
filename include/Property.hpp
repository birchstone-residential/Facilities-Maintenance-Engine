#ifndef __Property__hpp__
#define __Property__hpp__

#include "reports.hpp"

struct Property {
    Property() = default;
    ~Property() = default;

    std::string __name_;
    std::string __entrata_name_;
    unsigned    __id_;

    BoxScore_Availability                        __box_score_availability_;
    std::vector<BoxScore_MakeReadyStatus>        __box_score_make_ready_status_;
};

#endif // __Property__hpp__