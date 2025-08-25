#ifndef SIMULATOR_H
#define SIMULATOR_H

#include "maze.h"

/***
 * @brief 
 * irSensor here represents: 
 *  - Right = 82 (ASCII of 'R')
 *  - Left = 76 (ASCII of 'L')
 *  - Front = 70 (ASCII of 'F')
 */
void getSimulatedWall(CELL currentCell, ABSOLUTE_DIRECTION pointingDirection, WallState *frontWall, WallState *rightWall, WallState *leftWall);
#endif // SIMULATOR_H