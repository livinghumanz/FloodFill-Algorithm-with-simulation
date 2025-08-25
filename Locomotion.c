#include<stdio.h>
#include "maze.h"
#include "Locomotion.h"

uint8_t API_leftWall()
{
    // return 0 if no wall else return 1
    uint8_t w = 0;
    printf("\nEnter left wall ch: ");
    scanf("%hhu",&w);
    if(w == 1)
        return 1;
    else
        return 0;
}

uint8_t API_rightWall()
{
    // return 0 if no wall else return 1
    uint8_t w = 0;
    printf("\nEnter right wall ch: ");
    scanf("%hhu",&w);
    if(w == 1)
        return 1;
    else
        return 0;
}

uint8_t API_frontWall()
{
    // return 0 if no wall else return 1
    uint8_t w = 0;
    printf("\nEnter front wall ch: ");
    scanf("%hhu",&w);
    if(w == 1)
        return 1;
    else
        return 0;
}

void API_turnRight()
{
    printf("\n == Turn Right ==\n");
}

void API_turnLeft()
{
    printf("\n == Turn Left ==\n");
}

void API_goStraight()
{
    printf("\n == go Straight ==\n");
}

void API_uTurn()
{
    printf("\n == U-Turn ==\n");
}

void moveToCurrentLocation(uint8_t present_row_x, uint8_t present_col_y, uint8_t current_row_x, uint8_t current_col_y, ABSOLUTE_DIRECTION *compass)
{
    switch (*compass)
    {
    case NORTH:
        {
            printf("\n--- Facing: NORTH ----\n");
            if((present_row_x +1) == current_row_x)
            {
                // (x+1)
                API_turnRight();
                API_goStraight();
                *compass = EAST;

            } 
            else if((present_row_x -1) == current_row_x)
            {
                // (x-1)
                API_turnLeft();
                API_goStraight();
                *compass = WEST;
            }
            else if((present_col_y +1) == current_col_y)
            {
                // (y+1)
                API_goStraight();
            }
            else if((present_col_y -1) == current_col_y)
            {
                // (y-1)
                API_uTurn();
                API_goStraight();
                *compass = SOUTH;
            }
        }
        break;
    
    case SOUTH:
        {
            printf("\n--- Facing: SOUTH ----\n");
            if((present_row_x +1) == current_row_x)
            {
                // (x+1)
                API_turnLeft();
                API_goStraight();
                *compass = EAST;
            } 
            else if((present_row_x -1) == current_row_x)
            {
                // (x-1)
                API_turnRight();
                API_goStraight();
                *compass = WEST;
            }
            else if((present_col_y +1) == current_col_y)
            {
                // (y+1)
                API_uTurn();
                API_goStraight();
                *compass = NORTH;

            }
            else if((present_col_y -1) == current_col_y)
            {
                // (y-1)
                API_goStraight();
            }
        }
        break;
    
    case EAST:
        {
            printf("\n--- Facing: EAST ----\n");
            if((present_row_x +1) == current_row_x)
            {
                // (x+1)
                API_goStraight();
            } 
            else if((present_row_x -1) == current_row_x)
            {
                // (x-1)
                API_uTurn();
                API_goStraight();
                *compass = WEST;
            }
            else if((present_col_y +1) == current_col_y)
            {
                // (y+1)
                API_turnLeft();
                API_goStraight();
                *compass = NORTH;
            }
            else if((present_col_y -1) == current_col_y)
            {
                // (y-1)
                API_turnRight();
                API_goStraight();
                *compass = SOUTH;
            }
        }
        break;
    
    case WEST:
        {
            printf("\n--- Facing: WEST ----\n");
            if((present_row_x +1) == current_row_x)
            {
                // (x+1)
                API_uTurn();
                API_goStraight();
                *compass = EAST;
            } 
            else if((present_row_x -1) == current_row_x)
            {
                // (x-1)
                API_goStraight();
            }
            else if((present_col_y +1) == current_col_y)
            {
                // (y+1)
                API_turnRight();
                API_goStraight();
                *compass = NORTH;
            }
            else if((present_col_y -1) == current_col_y)
            {
                // (y-1)
                API_turnLeft();
                API_goStraight();
                *compass = SOUTH;
            }
        }
        break;
    
    default:
        break;
    }
}