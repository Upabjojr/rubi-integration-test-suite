# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 8 Special functions/8.10 Formal derivatives.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '8 Special functions/8.10 Formal derivatives.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
F, _xi_1, a, b, m, n = symbols('F _xi_1 a b m n')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=1,
        integral=sympy.Function('f')(x),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=1,
        integral=Derivative(sympy.Function('f')(x), x),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=1,
        integral=Derivative(sympy.Function('f')(x), (x, 2)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('u')(x), x)*Derivative(sympy.Function('u')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=Derivative(sympy.Function('u')(x), x)**2/2,
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)/sympy.Function('f')(x),
        variable=x,
        num_steps=2,
        integral=log(sympy.Function('f')(x)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)/(a + b*sympy.Function('f')(x)),
        variable=x,
        num_steps=2,
        integral=log(a + b*sympy.Function('f')(x))/b,
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(x)*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=2,
        integral=sympy.Function('f')(x)**2/2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sympy.Function('f')(x))*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=2,
        integral=a*sympy.Function('f')(x) + b*sympy.Function('f')(x)**2/2,
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)/sqrt(sympy.Function('f')(x)),
        variable=x,
        num_steps=2,
        integral=2*sqrt(sympy.Function('f')(x)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)/sqrt(a + b*sympy.Function('f')(x)),
        variable=x,
        num_steps=2,
        integral=2*sqrt(a + b*sympy.Function('f')(x))/b,
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(x)**n*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=2,
        integral=sympy.Function('f')(x)**(n + 1)/(n + 1),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sympy.Function('f')(x))**n*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=2,
        integral=(a + b*sympy.Function('f')(x))**(n + 1)/(b*(n + 1)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 2))/Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=2,
        integral=log(Derivative(sympy.Function('f')(x), x)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 2))/(a + b*Derivative(sympy.Function('f')(x), x)),
        variable=x,
        num_steps=2,
        integral=log(a + b*Derivative(sympy.Function('f')(x), x))/b,
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=Derivative(sympy.Function('f')(x), x)**2/2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*Derivative(sympy.Function('f')(x), x))*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=a*Derivative(sympy.Function('f')(x), x) + b*Derivative(sympy.Function('f')(x), x)**2/2,
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 2))/sqrt(Derivative(sympy.Function('f')(x), x)),
        variable=x,
        num_steps=2,
        integral=2*sqrt(Derivative(sympy.Function('f')(x), x)),
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), (x, 2))/sqrt(a + b*Derivative(sympy.Function('f')(x), x)),
        variable=x,
        num_steps=2,
        integral=2*sqrt(a + b*Derivative(sympy.Function('f')(x), x))/b,
    ),
    RubiTestSuiteCase(
        integrand=Derivative(sympy.Function('f')(x), x)**n*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=Derivative(sympy.Function('f')(x), x)**(n + 1)/(n + 1),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*Derivative(sympy.Function('f')(x), x))**n*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=(a + b*Derivative(sympy.Function('f')(x), x))**(n + 1)/(b*(n + 1)),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(sympy.Function('g')(x))*Derivative(sympy.Function('g')(x), x),
        variable=x,
        num_steps=1,
        integral=sympy.Function('CannotIntegrate')(sympy.Function('f')(sympy.Function('g')(x))*Derivative(sympy.Function('g')(x), x), x),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(Derivative(sympy.Function('g')(x), x))*Derivative(sympy.Function('g')(x), (x, 2)),
        variable=x,
        num_steps=1,
        integral=sympy.Function('CannotIntegrate')(sympy.Function('f')(Derivative(sympy.Function('g')(x), x))*Derivative(sympy.Function('g')(x), (x, 2)), x),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=-1,
        integral=sympy.Function('f')(x)*sympy.Function('g')(x),
    ),
    RubiTestSuiteCase(
        integrand=(-sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/sympy.Function('g')(x)**2,
        variable=x,
        num_steps=1,
        integral=sympy.Function('f')(x)/sympy.Function('g')(x),
    ),
    RubiTestSuiteCase(
        integrand=(-sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(sympy.Function('f')(x)*sympy.Function('g')(x)),
        variable=x,
        num_steps=1,
        integral=log(sympy.Function('f')(x)/sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(sympy.Function('f')(x)**2*sympy.Function('g')(x)**2 + 1),
        variable=x,
        num_steps=2,
        integral=atan(sympy.Function('f')(x)*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(-sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(sympy.Function('f')(x)**2 + sympy.Function('g')(x)**2),
        variable=x,
        num_steps=2,
        integral=atan(sympy.Function('f')(x)/sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=-(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(sympy.Function('f')(x)**2*sympy.Function('g')(x)**2 + 1),
        variable=x,
        num_steps=2,
        integral=-atan(sympy.Function('f')(x)*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(-sympy.Function('f')(x)**2*sympy.Function('g')(x)**2 + 1),
        variable=x,
        num_steps=2,
        integral=atanh(sympy.Function('f')(x)*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) - sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(sympy.Function('f')(x)**2 - sympy.Function('g')(x)**2),
        variable=x,
        num_steps=2,
        integral=atanh(sympy.Function('f')(x)/sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(m*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x) + n*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x))*sympy.Function('f')(x)**(m - 1)*sympy.Function('g')(x)**(n - 1)/(-sympy.Function('f')(x)**(2*m)*sympy.Function('g')(x)**(2*n) + 1),
        variable=x,
        num_steps=2,
        integral=atanh(sympy.Function('f')(x)**m*sympy.Function('g')(x)**n),
    ),
    RubiTestSuiteCase(
        integrand=(-m*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x) + n*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x))*sympy.Function('f')(x)**(m - 1)*sympy.Function('g')(x)**(n - 1)/(sympy.Function('f')(x)**(2*m) - sympy.Function('g')(x)**(2*n)),
        variable=x,
        num_steps=3,
        integral=atanh(sympy.Function('g')(x)**n/sympy.Function('f')(x)**m),
    ),
    RubiTestSuiteCase(
        integrand=(-m*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x) - n*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x))*sympy.Function('f')(x)**(m - 1)*sympy.Function('g')(x)**(-n - 1)/(sympy.Function('f')(x)**(2*m) - 1/sympy.Function('g')(x)**(2*n)),
        variable=x,
        num_steps=3,
        integral=atanh(1/(sympy.Function('f')(x)**m*sympy.Function('g')(x)**n)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sympy.Function('f')(x)*sympy.Function('g')(x)),
        variable=x,
        num_steps=2,
        integral=log(a + b*sympy.Function('f')(x)*sympy.Function('g')(x))/b,
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sympy.Function('f')(x)**2*sympy.Function('g')(x)**2),
        variable=x,
        num_steps=2,
        integral=atan(sqrt(b)*sympy.Function('f')(x)*sympy.Function('g')(x)/sqrt(a))/(sqrt(a)*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sympy.Function('f')(x)**3*sympy.Function('g')(x)**3),
        variable=x,
        num_steps=7,
        integral=log(a**(sympy.S(1)/3) + b**(sympy.S(1)/3)*sympy.Function('f')(x)*sympy.Function('g')(x))/(3*a**(sympy.S(2)/3)*b**(sympy.S(1)/3)) - log(a**(sympy.S(2)/3) - a**(sympy.S(1)/3)*b**(sympy.S(1)/3)*sympy.Function('f')(x)*sympy.Function('g')(x) + b**(sympy.S(2)/3)*sympy.Function('f')(x)**2*sympy.Function('g')(x)**2)/(6*a**(sympy.S(2)/3)*b**(sympy.S(1)/3)) - sqrt(3)*atan(sqrt(3)*(a**(sympy.S(1)/3) - 2*b**(sympy.S(1)/3)*sympy.Function('f')(x)*sympy.Function('g')(x))/(3*a**(sympy.S(1)/3)))/(3*a**(sympy.S(2)/3)*b**(sympy.S(1)/3)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x))),
        variable=x,
        num_steps=4,
        integral=-2*a*log(a + b*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)))/b**2 + 2*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x))/b,
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*(sympy.Function('f')(x)*sympy.Function('g')(x))**(sympy.S(3)/2)),
        variable=x,
        num_steps=8,
        integral=-2*log(a**(sympy.S(1)/3) + b**(sympy.S(1)/3)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)))/(3*a**(sympy.S(1)/3)*b**(sympy.S(2)/3)) + log(a**(sympy.S(2)/3) - a**(sympy.S(1)/3)*b**(sympy.S(1)/3)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)) + b**(sympy.S(2)/3)*sympy.Function('f')(x)*sympy.Function('g')(x))/(3*a**(sympy.S(1)/3)*b**(sympy.S(2)/3)) - 2*sqrt(3)*atan(sqrt(3)*(a**(sympy.S(1)/3) - 2*b**(sympy.S(1)/3)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)))/(3*a**(sympy.S(1)/3)))/(3*a**(sympy.S(1)/3)*b**(sympy.S(2)/3)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*(sympy.Function('f')(x)*sympy.Function('g')(x))**(sympy.S(5)/2)),
        variable=x,
        num_steps=8,
        integral=-2*log(a**(sympy.S(1)/5) + b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)))/(5*a**(sympy.S(3)/5)*b**(sympy.S(2)/5)) + (1 + sqrt(5))*log(2*a**(sympy.S(2)/5) - a**(sympy.S(1)/5)*b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)) + sqrt(5)*a**(sympy.S(1)/5)*b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)) + 2*b**(sympy.S(2)/5)*sympy.Function('f')(x)*sympy.Function('g')(x))/(10*a**(sympy.S(3)/5)*b**(sympy.S(2)/5)) + (1 - sqrt(5))*log(2*a**(sympy.S(2)/5) - sqrt(5)*a**(sympy.S(1)/5)*b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)) - a**(sympy.S(1)/5)*b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x)) + 2*b**(sympy.S(2)/5)*sympy.Function('f')(x)*sympy.Function('g')(x))/(10*a**(sympy.S(3)/5)*b**(sympy.S(2)/5)) - sqrt(10 - 2*sqrt(5))*atan(sqrt(1 - 2*sqrt(5)/5) + 2*sqrt(2)*b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x))/(a**(sympy.S(1)/5)*sqrt(sqrt(5) + 5)))/(5*a**(sympy.S(3)/5)*b**(sympy.S(2)/5)) - sqrt(2*sqrt(5) + 10)*atan(sqrt(2*sqrt(5)/5 + 1) - b**(sympy.S(1)/5)*sqrt(sympy.Function('f')(x)*sympy.Function('g')(x))*sqrt(2*sqrt(5)/5 + 2)/a**(sympy.S(1)/5))/(5*a**(sympy.S(3)/5)*b**(sympy.S(2)/5)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*(sympy.Function('f')(x)*sympy.Function('g')(x))**n),
        variable=x,
        num_steps=2,
        integral=sympy.Function('f')(x)*sympy.Function('g')(x)*hyper((1, 1/n), (1 + 1/n,), -b*(sympy.Function('f')(x)*sympy.Function('g')(x))**n/a)/a,
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sympy.Function('f')(x)**n*sympy.Function('g')(x)**n),
        variable=x,
        num_steps=2,
        integral=sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x)/(a + b*sympy.Function('f')(x)**n*sympy.Function('g')(x)**n), x) + sympy.Function('CannotIntegrate')(sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x)/(a + b*sympy.Function('f')(x)**n*sympy.Function('g')(x)**n), x),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(sin(x))*exp(x)*Subs(Derivative(sympy.Function('g')(_xi_1), _xi_1), _xi_1, exp(x)) + sympy.Function('g')(exp(x))*cos(x)*Subs(Derivative(sympy.Function('f')(_xi_1), _xi_1), _xi_1, sin(x)),
        variable=x,
        num_steps=-1,
        integral=sympy.Function('f')(sin(x))*sympy.Function('g')(exp(x)),
    ),
    RubiTestSuiteCase(
        integrand=F**(a + b*x)*Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=3,
        integral=F**(a + b*x)*b**2*sympy.Function('f')(x)*log(F)**2 - F**(a + b*x)*b*log(F)*Derivative(sympy.Function('f')(x), x) + F**(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)) - b**3*sympy.Function('CannotIntegrate')(F**(a + b*x)*sympy.Function('f')(x), x)*log(F)**3,
    ),
    RubiTestSuiteCase(
        integrand=F**(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=-F**(a + b*x)*b*sympy.Function('f')(x)*log(F) + F**(a + b*x)*Derivative(sympy.Function('f')(x), x) + b**2*sympy.Function('CannotIntegrate')(F**(a + b*x)*sympy.Function('f')(x), x)*log(F)**2,
    ),
    RubiTestSuiteCase(
        integrand=F**(a + b*x)*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=1,
        integral=F**(a + b*x)*sympy.Function('f')(x) - b*sympy.Function('CannotIntegrate')(F**(a + b*x)*sympy.Function('f')(x), x)*log(F),
    ),
    RubiTestSuiteCase(
        integrand=F**(a + b*x)*sympy.Function('f')(x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('CannotIntegrate')(F**(a + b*x)*sympy.Function('f')(x), x),
    ),
    RubiTestSuiteCase(
        integrand=F**(a + b*x)*b**3*sympy.Function('f')(x)*log(F)**3 + F**(a + b*x)*Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=4,
        integral=F**(a + b*x)*b**2*sympy.Function('f')(x)*log(F)**2 - F**(a + b*x)*b*log(F)*Derivative(sympy.Function('f')(x), x) + F**(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x)*Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=3,
        integral=b**3*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*cos(a + b*x), x) - b**2*sympy.Function('f')(x)*sin(a + b*x) - b*cos(a + b*x)*Derivative(sympy.Function('f')(x), x) + sin(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=-b**2*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*sin(a + b*x), x) - b*sympy.Function('f')(x)*cos(a + b*x) + sin(a + b*x)*Derivative(sympy.Function('f')(x), x),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x)*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=1,
        integral=-b*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*cos(a + b*x), x) + sympy.Function('f')(x)*sin(a + b*x),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(x)*sin(a + b*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*sin(a + b*x), x),
    ),
    RubiTestSuiteCase(
        integrand=-b**3*sympy.Function('f')(x)*cos(a + b*x) + sin(a + b*x)*Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=4,
        integral=-b**2*sympy.Function('f')(x)*sin(a + b*x) - b*cos(a + b*x)*Derivative(sympy.Function('f')(x), x) + sin(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
    ),
    RubiTestSuiteCase(
        integrand=cos(a + b*x)*Derivative(sympy.Function('f')(x), (x, 3)),
        variable=x,
        num_steps=3,
        integral=-b**3*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*sin(a + b*x), x) - b**2*sympy.Function('f')(x)*cos(a + b*x) + b*sin(a + b*x)*Derivative(sympy.Function('f')(x), x) + cos(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
    ),
    RubiTestSuiteCase(
        integrand=cos(a + b*x)*Derivative(sympy.Function('f')(x), (x, 2)),
        variable=x,
        num_steps=2,
        integral=-b**2*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*cos(a + b*x), x) + b*sympy.Function('f')(x)*sin(a + b*x) + cos(a + b*x)*Derivative(sympy.Function('f')(x), x),
    ),
    RubiTestSuiteCase(
        integrand=cos(a + b*x)*Derivative(sympy.Function('f')(x), x),
        variable=x,
        num_steps=1,
        integral=b*sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*sin(a + b*x), x) + sympy.Function('f')(x)*cos(a + b*x),
    ),
    RubiTestSuiteCase(
        integrand=sympy.Function('f')(x)*cos(a + b*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('CannotIntegrate')(sympy.Function('f')(x)*cos(a + b*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*cos(sympy.Function('f')(x)*sympy.Function('g')(x)),
        variable=x,
        num_steps=2,
        integral=sin(sympy.Function('f')(x)*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))/(a + b*sympy.Function('f')(x)**2*sympy.Function('g')(x)**2),
        variable=x,
        num_steps=2,
        integral=atan(sqrt(b)*sympy.Function('f')(x)*sympy.Function('g')(x)/sqrt(a))/(sqrt(a)*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*Subs(Derivative(sympy.Function('F')(_xi_1), _xi_1), _xi_1, sympy.Function('f')(x)*sympy.Function('g')(x)),
        variable=x,
        num_steps=2,
        integral=sympy.Function('F')(sympy.Function('f')(x)*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)*cos(sympy.Function('f')(x)**2*sympy.Function('g')(x)),
        variable=x,
        num_steps=2,
        integral=sin(sympy.Function('f')(x)**2*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)/(a + b*sympy.Function('f')(x)**4*sympy.Function('g')(x)**2),
        variable=x,
        num_steps=2,
        integral=atan(sqrt(b)*sympy.Function('f')(x)**2*sympy.Function('g')(x)/sqrt(a))/(sqrt(a)*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=(sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)*Subs(Derivative(sympy.Function('F')(_xi_1), _xi_1), _xi_1, sympy.Function('f')(x)**2*sympy.Function('g')(x)),
        variable=x,
        num_steps=2,
        integral=sympy.Function('F')(sympy.Function('f')(x)**2*sympy.Function('g')(x)),
    ),
    RubiTestSuiteCase(
        integrand=(3*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)*sympy.Function('g')(x)**2*cos(sympy.Function('f')(x)**2*sympy.Function('g')(x)**3),
        variable=x,
        num_steps=2,
        integral=sin(sympy.Function('f')(x)**2*sympy.Function('g')(x)**3),
    ),
    RubiTestSuiteCase(
        integrand=(3*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)*sympy.Function('g')(x)**2/(a + b*sympy.Function('f')(x)**4*sympy.Function('g')(x)**6),
        variable=x,
        num_steps=2,
        integral=atan(sqrt(b)*sympy.Function('f')(x)**2*sympy.Function('g')(x)**3/sqrt(a))/(sqrt(a)*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=(3*sympy.Function('f')(x)*Derivative(sympy.Function('g')(x), x) + 2*sympy.Function('g')(x)*Derivative(sympy.Function('f')(x), x))*sympy.Function('f')(x)*sympy.Function('g')(x)**2*Subs(Derivative(sympy.Function('F')(_xi_1), _xi_1), _xi_1, sympy.Function('f')(x)**2*sympy.Function('g')(x)**3),
        variable=x,
        num_steps=2,
        integral=sympy.Function('F')(sympy.Function('f')(x)**2*sympy.Function('g')(x)**3),
    ),
]
