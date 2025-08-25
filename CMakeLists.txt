cmake_minimum_required(VERSION 3.10)

# Set the project name and version
project(MyCProject VERSION 1.0)

# Gather all .c and .h files in the current directory
file(GLOB SOURCES 
    "*.c" 
    "*.h"
    "Simulation/*.c"
    "Simulation/*.h"
    )

# Add the executable with all .c files
add_executable(MyCProject ${SOURCES})

# Include the current directory for header files
target_include_directories(MyCProject PRIVATE
    ${CMAKE_SOURCE_DIR}  # This includes the current directory
    ${CMAKE_SOURCE_DIR}/Simulation/  # This includes the Simulation directory
)