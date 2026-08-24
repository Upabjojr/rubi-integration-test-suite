# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 0 Independent test suites/Bondarenko Problems.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '0 Independent test suites/Bondarenko Problems.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
z = symbols('z')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=1/(sin(z) + cos(z) + sqrt(2)),
        variable=z,
        num_steps=1,
        integral=-(-sqrt(2)*sin(z) + 1)/(-sin(z) + cos(z)),
    ),
    RubiTestSuiteCase(
        integrand=(sqrt(1 - x) + sqrt(x + 1))**(-2),
        variable=x,
        num_steps=4,
        integral=asin(x)/2 + sqrt(1 - x**2)/(2*x) - 1/(2*x),
    ),
    RubiTestSuiteCase(
        integrand=(cos(x) + 1)**(-2),
        variable=x,
        num_steps=2,
        integral=sin(x)/(3*cos(x) + 3) + sin(x)/(3*(cos(x) + 1)**2),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/sqrt(x + 1),
        variable=x,
        num_steps=5,
        integral=-sqrt(2)*sqrt(pi)*sin(1)*fresnelc(sqrt(2)*sqrt(x + 1)/sqrt(pi)) + sqrt(2)*sqrt(pi)*cos(1)*fresnels(sqrt(2)*sqrt(x + 1)/sqrt(pi)),
    ),
    RubiTestSuiteCase(
        integrand=(sin(x) + cos(x))**(-6),
        variable=x,
        num_steps=3,
        integral=-(-sin(x) + cos(x))/(15*(sin(x) + cos(x))**3) - (-sin(x) + cos(x))/(10*(sin(x) + cos(x))**5) + 2*sin(x)/(15*sin(x) + 15*cos(x)),
    ),
    RubiTestSuiteCase(
        integrand=log(x**4 + x**(-4)),
        variable=x,
        num_steps=22,
        integral=x*log(x**4 + x**(-4)) - 4*x - sqrt(2 - sqrt(2))*log(x**2 - x*sqrt(2 - sqrt(2)) + 1)/2 + sqrt(2 - sqrt(2))*log(x**2 + x*sqrt(2 - sqrt(2)) + 1)/2 - sqrt(sqrt(2) + 2)*log(x**2 - x*sqrt(sqrt(2) + 2) + 1)/2 + sqrt(sqrt(2) + 2)*log(x**2 + x*sqrt(sqrt(2) + 2) + 1)/2 - sqrt(2 - sqrt(2))*atan((-2*x + sqrt(sqrt(2) + 2))/sqrt(2 - sqrt(2))) + sqrt(2 - sqrt(2))*atan((2*x + sqrt(sqrt(2) + 2))/sqrt(2 - sqrt(2))) - sqrt(sqrt(2) + 2)*atan((-2*x + sqrt(2 - sqrt(2)))/sqrt(sqrt(2) + 2)) + sqrt(sqrt(2) + 2)*atan((2*x + sqrt(2 - sqrt(2)))/sqrt(sqrt(2) + 2)),
    ),
    RubiTestSuiteCase(
        integrand=log(x + 1)/(x*sqrt(sqrt(x + 1) + 1)),
        variable=x,
        num_steps=-1,
        integral=2*sqrt(2)*log(1 - sqrt(sqrt(x + 1) + 1))*atanh(sqrt(2)/2) - sqrt(2)*log(x + 1)*atanh(sqrt(2)*sqrt(sqrt(x + 1) + 1)/2) - 2*sqrt(2)*log(sqrt(sqrt(x + 1) + 1) + 1)*atanh(sqrt(2)/2) - 8*atanh(sqrt(sqrt(x + 1) + 1)) + sqrt(2)*polylog(2, -sqrt(2)*(1 - sqrt(sqrt(x + 1) + 1))/(2 - sqrt(2))) - sqrt(2)*polylog(2, sqrt(2)*(1 - sqrt(sqrt(x + 1) + 1))/(sqrt(2) + 2)) - sqrt(2)*polylog(2, -sqrt(2)*(sqrt(sqrt(x + 1) + 1) + 1)/(2 - sqrt(2))) + sqrt(2)*polylog(2, sqrt(2)*(sqrt(sqrt(x + 1) + 1) + 1)/(sqrt(2) + 2)) - 2*log(x + 1)/sqrt(sqrt(x + 1) + 1),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(sqrt(x + 1) + 1)*log(x + 1)/x,
        variable=x,
        num_steps=-1,
        integral=4*sqrt(sqrt(x + 1) + 1)*log(x + 1) - 16*sqrt(sqrt(x + 1) + 1) + 4*sqrt(2)*log(1 - sqrt(sqrt(x + 1) + 1))*atanh(sqrt(2)/2) - 2*sqrt(2)*log(x + 1)*atanh(sqrt(2)*sqrt(sqrt(x + 1) + 1)/2) - 4*sqrt(2)*log(sqrt(sqrt(x + 1) + 1) + 1)*atanh(sqrt(2)/2) + 16*atanh(sqrt(sqrt(x + 1) + 1)) + 2*sqrt(2)*polylog(2, -sqrt(2)*(1 - sqrt(sqrt(x + 1) + 1))/(2 - sqrt(2))) - 2*sqrt(2)*polylog(2, sqrt(2)*(1 - sqrt(sqrt(x + 1) + 1))/(sqrt(2) + 2)) - 2*sqrt(2)*polylog(2, -sqrt(2)*(sqrt(sqrt(x + 1) + 1) + 1)/(2 - sqrt(2))) + 2*sqrt(2)*polylog(2, sqrt(2)*(sqrt(sqrt(x + 1) + 1) + 1)/(sqrt(2) + 2)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(x + sqrt(x**2 + 1)) + 1),
        variable=x,
        num_steps=4,
        integral=sqrt(x + sqrt(x**2 + 1)) + log(x + sqrt(x**2 + 1))/2 - 2*log(sqrt(x + sqrt(x**2 + 1)) + 1) - 1/(2*x + 2*sqrt(x**2 + 1)) + 1/sqrt(x + sqrt(x**2 + 1)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x + 1)/(x + sqrt(sqrt(x + 1) + 1)),
        variable=x,
        num_steps=6,
        integral=2*sqrt(x + 1) + 8*sqrt(5)*atanh(sqrt(5)*(2*sqrt(sqrt(x + 1) + 1) + 1)/5)/5,
    ),
    RubiTestSuiteCase(
        integrand=1/(x - sqrt(sqrt(x + 1) + 1)),
        variable=x,
        num_steps=5,
        integral=(2 - 2*sqrt(5)/5)*log(-2*sqrt(sqrt(x + 1) + 1) + 1 + sqrt(5)) + (2*sqrt(5)/5 + 2)*log(-2*sqrt(sqrt(x + 1) + 1) - sqrt(5) + 1),
    ),
    RubiTestSuiteCase(
        integrand=x/(x + sqrt(1 - sqrt(x + 1))),
        variable=x,
        num_steps=6,
        integral=-4*sqrt(1 - sqrt(x + 1)) + (1 - sqrt(x + 1))**2 + 2*sqrt(x + 1) + 8*sqrt(5)*atanh(sqrt(5)*(2*sqrt(1 - sqrt(x + 1)) + 1)/5)/5,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x + sqrt(x + 1))/(sqrt(x + 1)*(x**2 + 1)),
        variable=x,
        num_steps=20,
        integral=I*atan((-(1 - 2*sqrt(1 + I))*sqrt(x + 1) + 2 + sqrt(1 + I))/(2*sqrt(-I + sqrt(1 + I))*sqrt(x + sqrt(x + 1))))/(2*sqrt(-(1 + I)/(-sqrt(1 + I) + I))) - I*atan((-(1 - 2*sqrt(1 - I))*sqrt(x + 1) + 2 + sqrt(1 - I))/(2*sqrt(x + sqrt(x + 1))*sqrt(sqrt(1 - I) + I)))/(2*sqrt((1 - I)/(sqrt(1 - I) + I))) + I*atanh((-(1 + 2*sqrt(1 - I))*sqrt(x + 1) + 2 - sqrt(1 - I))/(2*sqrt(-I + sqrt(1 - I))*sqrt(x + sqrt(x + 1))))/(2*sqrt(-(1 - I)/(-sqrt(1 - I) + I))) - I*atanh((-(1 + 2*sqrt(1 + I))*sqrt(x + 1) + 2 - sqrt(1 + I))/(2*sqrt(x + sqrt(x + 1))*sqrt(sqrt(1 + I) + I)))/(2*sqrt((1 + I)/(sqrt(1 + I) + I))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x + sqrt(x + 1))/(x**2 + 1),
        variable=x,
        num_steps=22,
        integral=-I*sqrt(-I + sqrt(1 + I))*atan((-(1 - 2*sqrt(1 + I))*sqrt(x + 1) + 2 + sqrt(1 + I))/(2*sqrt(-I + sqrt(1 + I))*sqrt(x + sqrt(x + 1))))/2 + I*sqrt(sqrt(1 - I) + I)*atan((-(1 - 2*sqrt(1 - I))*sqrt(x + 1) + 2 + sqrt(1 - I))/(2*sqrt(x + sqrt(x + 1))*sqrt(sqrt(1 - I) + I)))/2 + I*sqrt(-I + sqrt(1 - I))*atanh((-(1 + 2*sqrt(1 - I))*sqrt(x + 1) + 2 - sqrt(1 - I))/(2*sqrt(-I + sqrt(1 - I))*sqrt(x + sqrt(x + 1))))/2 - I*sqrt(sqrt(1 + I) + I)*atanh((-(1 + 2*sqrt(1 + I))*sqrt(x + 1) + 2 - sqrt(1 + I))/(2*sqrt(x + sqrt(x + 1))*sqrt(sqrt(1 + I) + I)))/2,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(sqrt(x) + sqrt(2*sqrt(x) + 2*x + 1) + 1),
        variable=x,
        num_steps=2,
        integral=2*sqrt(sqrt(x) + sqrt(2*sqrt(x) + 2*x + 1) + 1)*(6*x**(sympy.S(3)/2) + sqrt(x) - (2 - sqrt(x))*sqrt(2*sqrt(x) + 2*x + 1) + 2)/(15*sqrt(x)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(sqrt(x) + sqrt(2*sqrt(2)*sqrt(x) + 2*x + 2) + sqrt(2)),
        variable=x,
        num_steps=3,
        integral=2*sqrt(2)*sqrt(sqrt(x) + sqrt(2)*sqrt(sqrt(2)*sqrt(x) + x + 1) + sqrt(2))*(3*sqrt(2)*x**(sympy.S(3)/2) + sqrt(2)*sqrt(x) - sqrt(2)*(-sqrt(x) + 2*sqrt(2))*sqrt(sqrt(2)*sqrt(x) + x + 1) + 4)/(15*sqrt(x)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x + sqrt(x + 1))/x**2,
        variable=x,
        num_steps=7,
        integral=-atan((sqrt(x + 1) + 3)/(2*sqrt(x + sqrt(x + 1))))/4 + 3*atanh((1 - 3*sqrt(x + 1))/(2*sqrt(x + sqrt(x + 1))))/4 - sqrt(x + sqrt(x + 1))/x,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(sqrt(1 + 1/x) + 1/x),
        variable=x,
        num_steps=7,
        integral=x*sqrt(sqrt(1 + 1/x) + 1/x) + atan((sqrt(1 + 1/x) + 3)/(2*sqrt(sqrt(1 + 1/x) + 1/x)))/4 - 3*atanh((1 - 3*sqrt(1 + 1/x))/(2*sqrt(sqrt(1 + 1/x) + 1/x)))/4,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(1 + exp(-x))/(exp(x) - exp(-x)),
        variable=x,
        num_steps=6,
        integral=-sqrt(2)*atanh(sqrt(2)*sqrt(1 + exp(-x))/2),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(1 + exp(-x))/sinh(x),
        variable=x,
        num_steps=7,
        integral=-2*sqrt(2)*atanh(sqrt(2)*sqrt(1 + exp(-x))/2),
    ),
    RubiTestSuiteCase(
        integrand=(cos(x) + cos(3*x))**(-5),
        variable=x,
        num_steps=-45,
        integral=-tan(x)*sec(x)**3/128 - 43*tan(x)*sec(x)/256 + 1483*sqrt(2)*atanh(sqrt(2)*sin(x))/1024 - 523*atanh(sin(x))/256 - 437*sin(x)/(512 - 1024*sin(x)**2) + 203*sin(x)/(768*(1 - 2*sin(x)**2)**2) - 17*sin(x)/(192*(1 - 2*sin(x)**2)**3) + sin(x)/(32*(1 - 2*sin(x)**2)**4),
    ),
    RubiTestSuiteCase(
        integrand=(sin(x) + cos(x) + 1)**(-2),
        variable=x,
        num_steps=3,
        integral=-(-sin(x) + cos(x))/(sin(x) + cos(x) + 1) - log(tan(x/2) + 1),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(tanh(4*x) + 1),
        variable=x,
        num_steps=2,
        integral=sqrt(2)*atanh(sqrt(2)*sqrt(tanh(4*x) + 1)/2)/4,
    ),
    RubiTestSuiteCase(
        integrand=tanh(x)/sqrt(exp(2*x) + exp(x)),
        variable=x,
        num_steps=-11,
        integral=2*sqrt(exp(2*x) + exp(x))*exp(-x) + atan(((1 + 2*I)*exp(x) + I)/(2*sqrt(1 - I)*sqrt(exp(2*x) + exp(x))))/sqrt(1 - I) - atan((-(1 - 2*I)*exp(x) + I)/(2*sqrt(1 + I)*sqrt(exp(2*x) + exp(x))))/sqrt(1 + I),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(sinh(2*x)/cosh(x)),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(2)*I*sqrt(sinh(x))*elliptic_e(I*x/2 - pi/4, 2)/sqrt(I*sinh(x)),
        alternative_integral=-2*I*sqrt(sinh(2*x)*sech(x))*elliptic_e(I*x/2 - pi/4, 2)/sqrt(I*sinh(x)),
    ),
    RubiTestSuiteCase(
        integrand=log(x**2 + sqrt(1 - x**2)),
        variable=x,
        num_steps=-31,
        integral=x*log(x**2 + sqrt(1 - x**2)) - 2*x - asin(x) + sqrt(sympy.S.Half + sqrt(5)/2)*atan(sqrt(2)*x/sqrt(1 + sqrt(5))) + sqrt(sympy.S.Half + sqrt(5)/2)*atan(x*sqrt(sympy.S.Half + sqrt(5)/2)/sqrt(1 - x**2)) + sqrt(sympy.S(-1)/2 + sqrt(5)/2)*atanh(sqrt(2)*x/sqrt(-1 + sqrt(5))) - sqrt(sympy.S(-1)/2 + sqrt(5)/2)*atanh(x*sqrt(sympy.S(-1)/2 + sqrt(5)/2)/sqrt(1 - x**2)),
    ),
    RubiTestSuiteCase(
        integrand=log(exp(x) + 1)/(exp(2*x) + 1),
        variable=x,
        num_steps=12,
        integral=-log((sympy.S(-1)/2 - I/2)*(exp(x) + I))*log(exp(x) + 1)/2 - log((sympy.S.Half - I/2)*(-exp(x) + I))*log(exp(x) + 1)/2 - polylog(2, (sympy.S.Half - I/2)*(exp(x) + 1))/2 - polylog(2, (sympy.S.Half + I/2)*(exp(x) + 1))/2 - polylog(2, -exp(x)),
    ),
    RubiTestSuiteCase(
        integrand=log(cosh(x)**2 + 1)**2*cosh(x),
        variable=x,
        num_steps=13,
        integral=8*sqrt(2)*log(2*sqrt(2)/(I*sinh(x) + sqrt(2)))*atan(sqrt(2)*sinh(x)/2) + log(sinh(x)**2 + 2)**2*sinh(x) - 4*log(sinh(x)**2 + 2)*sinh(x) + 4*sqrt(2)*log(sinh(x)**2 + 2)*atan(sqrt(2)*sinh(x)/2) + 8*sinh(x) + 4*sqrt(2)*I*atan(sqrt(2)*sinh(x)/2)**2 - 8*sqrt(2)*atan(sqrt(2)*sinh(x)/2) + 4*sqrt(2)*I*polylog(2, 1 - 2*sqrt(2)/(I*sinh(x) + sqrt(2))),
    ),
    RubiTestSuiteCase(
        integrand=log(sinh(x) + cosh(x)**2)**2*cosh(x),
        variable=x,
        num_steps=28,
        integral=-(1 + sqrt(3)*I)*log(sqrt(3)*I*(2*sinh(x) + 1 - sqrt(3)*I)/6)*log(2*sinh(x) + 1 + sqrt(3)*I) - (1 - sqrt(3)*I)*log(-sqrt(3)*I*(2*sinh(x) + 1 + sqrt(3)*I)/6)*log(2*sinh(x) + 1 - sqrt(3)*I) - (sympy.S.Half - sqrt(3)*I/2)*log(2*sinh(x) + 1 - sqrt(3)*I)**2 + (1 - sqrt(3)*I)*log(2*sinh(x) + 1 - sqrt(3)*I)*log(sinh(x)**2 + sinh(x) + 1) - (sympy.S.Half + sqrt(3)*I/2)*log(2*sinh(x) + 1 + sqrt(3)*I)**2 + (1 + sqrt(3)*I)*log(2*sinh(x) + 1 + sqrt(3)*I)*log(sinh(x)**2 + sinh(x) + 1) + log(sinh(x)**2 + sinh(x) + 1)**2*sinh(x) - 4*log(sinh(x)**2 + sinh(x) + 1)*sinh(x) - 2*log(sinh(x)**2 + sinh(x) + 1) + 8*sinh(x) - 4*sqrt(3)*atan(sqrt(3)*(2*sinh(x) + 1)/3) - (1 + sqrt(3)*I)*polylog(2, -sqrt(3)*(2*I*sinh(x) - sqrt(3) + I)/6) - (1 - sqrt(3)*I)*polylog(2, sqrt(3)*(2*I*sinh(x) + sqrt(3) + I)/6),
    ),
    RubiTestSuiteCase(
        integrand=log(x + sqrt(x + 1))/(x**2 + 1),
        variable=x,
        num_steps=44,
        integral=-I*log((2*sqrt(x + 1) + 1 + sqrt(5))/(1 + sqrt(5) - 2*sqrt(1 - I)))*log(sqrt(x + 1) + sqrt(1 - I))/2 - I*log((2*sqrt(x + 1) + 1 + sqrt(5))/(1 + sqrt(5) + 2*sqrt(1 - I)))*log(-sqrt(x + 1) + sqrt(1 - I))/2 + I*log((2*sqrt(x + 1) + 1 + sqrt(5))/(1 + sqrt(5) - 2*sqrt(1 + I)))*log(sqrt(x + 1) + sqrt(1 + I))/2 + I*log((2*sqrt(x + 1) + 1 + sqrt(5))/(1 + sqrt(5) + 2*sqrt(1 + I)))*log(-sqrt(x + 1) + sqrt(1 + I))/2 - I*log((2*sqrt(x + 1) - sqrt(5) + 1)/(-sqrt(5) + 1 - 2*sqrt(1 - I)))*log(sqrt(x + 1) + sqrt(1 - I))/2 - I*log((2*sqrt(x + 1) - sqrt(5) + 1)/(-sqrt(5) + 1 + 2*sqrt(1 - I)))*log(-sqrt(x + 1) + sqrt(1 - I))/2 + I*log((2*sqrt(x + 1) - sqrt(5) + 1)/(-sqrt(5) + 1 - 2*sqrt(1 + I)))*log(sqrt(x + 1) + sqrt(1 + I))/2 + I*log((2*sqrt(x + 1) - sqrt(5) + 1)/(-sqrt(5) + 1 + 2*sqrt(1 + I)))*log(-sqrt(x + 1) + sqrt(1 + I))/2 + I*log(x + sqrt(x + 1))*log(-sqrt(x + 1) + sqrt(1 - I))/2 - I*log(x + sqrt(x + 1))*log(-sqrt(x + 1) + sqrt(1 + I))/2 + I*log(x + sqrt(x + 1))*log(sqrt(x + 1) + sqrt(1 - I))/2 - I*log(x + sqrt(x + 1))*log(sqrt(x + 1) + sqrt(1 + I))/2 - I*polylog(2, (-2*sqrt(x + 1) + 2*sqrt(1 - I))/(1 + sqrt(5) + 2*sqrt(1 - I)))/2 - I*polylog(2, (-2*sqrt(x + 1) + 2*sqrt(1 - I))/(-sqrt(5) + 1 + 2*sqrt(1 - I)))/2 + I*polylog(2, (-2*sqrt(x + 1) + 2*sqrt(1 + I))/(1 + sqrt(5) + 2*sqrt(1 + I)))/2 + I*polylog(2, (-2*sqrt(x + 1) + 2*sqrt(1 + I))/(-sqrt(5) + 1 + 2*sqrt(1 + I)))/2 - I*polylog(2, -(2*sqrt(x + 1) + 2*sqrt(1 - I))/(1 + sqrt(5) - 2*sqrt(1 - I)))/2 - I*polylog(2, -(2*sqrt(x + 1) + 2*sqrt(1 - I))/(-sqrt(5) + 1 - 2*sqrt(1 - I)))/2 + I*polylog(2, -(2*sqrt(x + 1) + 2*sqrt(1 + I))/(1 + sqrt(5) - 2*sqrt(1 + I)))/2 + I*polylog(2, -(2*sqrt(x + 1) + 2*sqrt(1 + I))/(-sqrt(5) + 1 - 2*sqrt(1 + I)))/2,
    ),
    RubiTestSuiteCase(
        integrand=log(x + sqrt(x + 1))**2/(x + 1)**2,
        variable=x,
        num_steps=35,
        integral=-(sqrt(5) + 3)*log(sqrt(5)*(2*sqrt(x + 1) + 1 + sqrt(5))/10)*log(2*sqrt(x + 1) - sqrt(5) + 1) - (3 - sqrt(5))*log(-sqrt(5)*(2*sqrt(x + 1) - sqrt(5) + 1)/10)*log(2*sqrt(x + 1) + 1 + sqrt(5)) - 6*log(sqrt(x + 1))*log(x + sqrt(x + 1)) + 6*log(sqrt(x + 1))*log(2*sqrt(x + 1)/(1 + sqrt(5)) + 1) + log(x + 1) + (3 - sqrt(5))*log(x + sqrt(x + 1))*log(2*sqrt(x + 1) + 1 + sqrt(5)) + (sqrt(5) + 3)*log(x + sqrt(x + 1))*log(2*sqrt(x + 1) - sqrt(5) + 1) - (sympy.S(3)/2 - sqrt(5)/2)*log(2*sqrt(x + 1) + 1 + sqrt(5))**2 - (1 - sqrt(5))*log(2*sqrt(x + 1) + 1 + sqrt(5)) - (sqrt(5)/2 + sympy.S(3)/2)*log(2*sqrt(x + 1) - sqrt(5) + 1)**2 - (1 + sqrt(5))*log(2*sqrt(x + 1) - sqrt(5) + 1) + 6*log(sympy.S(-1)/2 + sqrt(5)/2)*log(2*sqrt(x + 1) - sqrt(5) + 1) - (3 - sqrt(5))*polylog(2, sqrt(5)*(2*sqrt(x + 1) + 1 + sqrt(5))/10) - (sqrt(5) + 3)*polylog(2, -sqrt(5)*(2*sqrt(x + 1) - sqrt(5) + 1)/10) + 6*polylog(2, -2*sqrt(x + 1)/(1 + sqrt(5))) - 6*polylog(2, 2*sqrt(x + 1)/(1 - sqrt(5)) + 1) - log(x + sqrt(x + 1))**2/(x + 1) + 2*log(x + sqrt(x + 1))/sqrt(x + 1),
    ),
    RubiTestSuiteCase(
        integrand=log(x + sqrt(x + 1))/x,
        variable=x,
        num_steps=21,
        integral=-log(-(2*sqrt(x + 1) + 1 + sqrt(5))/(1 - sqrt(5)))*log(sqrt(x + 1) + 1) - log(-(2*sqrt(x + 1) - sqrt(5) + 1)/(1 + sqrt(5)))*log(sqrt(x + 1) + 1) - log((2*sqrt(x + 1) - sqrt(5) + 1)/(3 - sqrt(5)))*log(sqrt(x + 1) - 1) - log((2*sqrt(x + 1) + 1 + sqrt(5))/(sqrt(5) + 3))*log(sqrt(x + 1) - 1) + log(x + sqrt(x + 1))*log(sqrt(x + 1) - 1) + log(x + sqrt(x + 1))*log(sqrt(x + 1) + 1) - polylog(2, (2*sqrt(x + 1) + 2)/(1 - sqrt(5))) - polylog(2, (2*sqrt(x + 1) + 2)/(1 + sqrt(5))) - polylog(2, (2 - 2*sqrt(x + 1))/(3 - sqrt(5))) - polylog(2, (2 - 2*sqrt(x + 1))/(sqrt(5) + 3)),
    ),
    RubiTestSuiteCase(
        integrand=atan(2*tan(x)),
        variable=x,
        num_steps=7,
        integral=I*x*log(1 - 3*exp(2*I*x))/2 - I*x*log(1 - exp(2*I*x)/3)/2 + x*atan(2*tan(x)) - polylog(2, exp(2*I*x)/3)/4 + polylog(2, 3*exp(2*I*x))/4,
    ),
    RubiTestSuiteCase(
        integrand=log(x)*atan(x)/x,
        variable=x,
        num_steps=5,
        integral=I*log(x)*polylog(2, -I*x)/2 - I*log(x)*polylog(2, I*x)/2 - I*polylog(3, -I*x)/2 + I*polylog(3, I*x)/2,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x**2 + 1)*atan(x)**2,
        variable=x,
        num_steps=10,
        integral=x*sqrt(x**2 + 1)*atan(x)**2/2 - sqrt(x**2 + 1)*atan(x) + asinh(x) - I*atan(x)**2*atan(exp(I*atan(x))) + I*atan(x)*polylog(2, -I*exp(I*atan(x))) - I*atan(x)*polylog(2, I*exp(I*atan(x))) - polylog(3, -I*exp(I*atan(x))) + polylog(3, I*exp(I*atan(x))),
    ),
]
