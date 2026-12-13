cmake_minimum_required(VERSION 3.20)
project(PSXTitle C CXX)
# PSXRecomp and its launcher UI live in external/ (pinned git submodules).
set(PSXRECOMP_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/external/psxrecomp" CACHE PATH "Shared engine")
set(RECOMP_UI_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/external/recomp-ui" CACHE PATH "Path to recomp-ui")
# The port runs on the free OpenBIOS only: no retail BIOS is needed to build or to play.
set(PSXT_BIOS_STEMS OpenBIOS)
include("${PSXRECOMP_ROOT}/cmake/PsxTitle.cmake")
psxrecomp_add_title()
