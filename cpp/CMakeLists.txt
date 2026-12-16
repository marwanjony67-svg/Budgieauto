cmake_minimum_required(VERSION 3.16)
project(BudgieAutoCpp VERSION 1.0.0 LANGUAGES CXX)

add_executable(BudgieAutoCpp main.cpp)
target_compile_features(BudgieAutoCpp PRIVATE cxx_std_17)

if(MSVC)
    target_compile_options(BudgieAutoCpp PRIVATE /W4 /permissive-)
else()
    target_compile_options(BudgieAutoCpp PRIVATE -Wall -Wextra -Wpedantic)
endif()
