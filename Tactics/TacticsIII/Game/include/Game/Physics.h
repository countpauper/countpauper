#pragma once
#include "Orientation.h"
#include "Cell.h"

namespace Game 
{
class Stack;

class Physics 
{   // Place holder base class, later can be used as computation agent in multi threaded setup 
protected:
    Physics(float gravity) : gravity(gravity) {}
//    float PressureForce(Cell& up, Cell& down, float area, Orientation axis, float dt) const;
    void Pressure(Cell& first, Cell::Height firstHeight, Cell& second, Cell::Height secondHeight, float area, Orientation axis, float dt) const;
    float gravity;
};

class Vertical : public Physics 
{
public:
    explicit Vertical(float gravity=9.80665f);
    void operator()(float dt, Stack& Stack) const;

};

class Viscosity : public Physics 
{
public:
    Viscosity();
    void operator()(float dt, Stack& Stack) const;
};

}