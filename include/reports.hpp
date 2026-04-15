#ifndef __reports__hpp__
#define __reports__hpp__

#include <vector>

struct BoxScore_Availability
{
    std::string __property_;
    float       __exposure_;
};

struct BoxScore_MakeReadyStatus
{
    std::string __property_;
    std::string __status_;
    int         __vacant_rented_;
    int         __vacant_unrented_;
    int         __total_vacant_;
    float       __percent_;
};

#endif // __reports__hpp__