# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 6 Hyperbolic functions/6.2 Hyperbolic cosine/6.2.3 (e x)^m (a+b cosh(c+d x^n))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '6 Hyperbolic functions/6.2 Hyperbolic cosine/6.2.3 (e x)^m (a+b cosh(c+d x^n))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, m, n, p = symbols('a b c d e m n p')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**3*cosh(a + b*x**2),
        variable=x,
        num_steps=3,
        integral=x**2*sinh(a + b*x**2)/(2*b) - cosh(a + b*x**2)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(a + b*x**2),
        variable=x,
        num_steps=4,
        integral=x*sinh(a + b*x**2)/(2*b) - sqrt(pi)*exp(a)*erfi(sqrt(b)*x)/(8*b**(sympy.S(3)/2)) + sqrt(pi)*exp(-a)*erf(sqrt(b)*x)/(8*b**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*x**2),
        variable=x,
        num_steps=2,
        integral=sinh(a + b*x**2)/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2),
        variable=x,
        num_steps=3,
        integral=sqrt(pi)*exp(a)*erfi(sqrt(b)*x)/(4*sqrt(b)) + sqrt(pi)*exp(-a)*erf(sqrt(b)*x)/(4*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)/x,
        variable=x,
        num_steps=3,
        integral=sinh(a)*Shi(b*x**2)/2 + cosh(a)*Chi(b*x**2)/2,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)/x**2,
        variable=x,
        num_steps=4,
        integral=sqrt(pi)*sqrt(b)*exp(a)*erfi(sqrt(b)*x)/2 - sqrt(pi)*sqrt(b)*exp(-a)*erf(sqrt(b)*x)/2 - cosh(a + b*x**2)/x,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)/x**3,
        variable=x,
        num_steps=5,
        integral=b*sinh(a)*Chi(b*x**2)/2 + b*cosh(a)*Shi(b*x**2)/2 - cosh(a + b*x**2)/(2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=x**3*cosh(a + b*x**2)**2,
        variable=x,
        num_steps=3,
        integral=x**4/8 + x**2*sinh(a + b*x**2)*cosh(a + b*x**2)/(4*b) - cosh(a + b*x**2)**2/(8*b**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(a + b*x**2)**2,
        variable=x,
        num_steps=6,
        integral=x**3/6 + x*sinh(2*a + 2*b*x**2)/(8*b) - sqrt(2)*sqrt(pi)*exp(2*a)*erfi(sqrt(2)*sqrt(b)*x)/(64*b**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*exp(-2*a)*erf(sqrt(2)*sqrt(b)*x)/(64*b**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*x**2)**2,
        variable=x,
        num_steps=3,
        integral=x**2/4 + sinh(a + b*x**2)*cosh(a + b*x**2)/(4*b),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**2,
        variable=x,
        num_steps=5,
        integral=x/2 + sqrt(2)*sqrt(pi)*exp(2*a)*erfi(sqrt(2)*sqrt(b)*x)/(16*sqrt(b)) + sqrt(2)*sqrt(pi)*exp(-2*a)*erf(sqrt(2)*sqrt(b)*x)/(16*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**2/x,
        variable=x,
        num_steps=5,
        integral=log(x)/2 + sinh(2*a)*Shi(2*b*x**2)/4 + cosh(2*a)*Chi(2*b*x**2)/4,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**2/x**2,
        variable=x,
        num_steps=6,
        integral=sqrt(2)*sqrt(pi)*sqrt(b)*exp(2*a)*erfi(sqrt(2)*sqrt(b)*x)/4 - sqrt(2)*sqrt(pi)*sqrt(b)*exp(-2*a)*erf(sqrt(2)*sqrt(b)*x)/4 - cosh(a + b*x**2)**2/x,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**2/x**3,
        variable=x,
        num_steps=7,
        integral=b*sinh(2*a)*Chi(2*b*x**2)/2 + b*cosh(2*a)*Shi(2*b*x**2)/2 - cosh(2*a + 2*b*x**2)/(4*x**2) - 1/(4*x**2),
    ),
    RubiTestSuiteCase(
        integrand=x**3*cosh(a + b*x**2)**3,
        variable=x,
        num_steps=4,
        integral=x**2*sinh(a + b*x**2)*cosh(a + b*x**2)**2/(6*b) + x**2*sinh(a + b*x**2)/(3*b) - cosh(a + b*x**2)**3/(18*b**2) - cosh(a + b*x**2)/(3*b**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(a + b*x**2)**3,
        variable=x,
        num_steps=10,
        integral=3*x*sinh(a + b*x**2)/(8*b) + x*sinh(3*a + 3*b*x**2)/(24*b) - sqrt(3)*sqrt(pi)*exp(3*a)*erfi(sqrt(3)*sqrt(b)*x)/(288*b**(sympy.S(3)/2)) - 3*sqrt(pi)*exp(a)*erfi(sqrt(b)*x)/(32*b**(sympy.S(3)/2)) + 3*sqrt(pi)*exp(-a)*erf(sqrt(b)*x)/(32*b**(sympy.S(3)/2)) + sqrt(3)*sqrt(pi)*exp(-3*a)*erf(sqrt(3)*sqrt(b)*x)/(288*b**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*x**2)**3,
        variable=x,
        num_steps=3,
        integral=sinh(a + b*x**2)**3/(6*b) + sinh(a + b*x**2)/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**3,
        variable=x,
        num_steps=8,
        integral=sqrt(3)*sqrt(pi)*exp(3*a)*erfi(sqrt(3)*sqrt(b)*x)/(48*sqrt(b)) + 3*sqrt(pi)*exp(a)*erfi(sqrt(b)*x)/(16*sqrt(b)) + 3*sqrt(pi)*exp(-a)*erf(sqrt(b)*x)/(16*sqrt(b)) + sqrt(3)*sqrt(pi)*exp(-3*a)*erf(sqrt(3)*sqrt(b)*x)/(48*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**3/x,
        variable=x,
        num_steps=8,
        integral=3*sinh(a)*Shi(b*x**2)/8 + sinh(3*a)*Shi(3*b*x**2)/8 + 3*cosh(a)*Chi(b*x**2)/8 + cosh(3*a)*Chi(3*b*x**2)/8,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**3/x**2,
        variable=x,
        num_steps=9,
        integral=sqrt(3)*sqrt(pi)*sqrt(b)*exp(3*a)*erfi(sqrt(3)*sqrt(b)*x)/8 + 3*sqrt(pi)*sqrt(b)*exp(a)*erfi(sqrt(b)*x)/8 - 3*sqrt(pi)*sqrt(b)*exp(-a)*erf(sqrt(b)*x)/8 - sqrt(3)*sqrt(pi)*sqrt(b)*exp(-3*a)*erf(sqrt(3)*sqrt(b)*x)/8 - cosh(a + b*x**2)**3/x,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**2)**3/x**3,
        variable=x,
        num_steps=12,
        integral=3*b*sinh(a)*Chi(b*x**2)/8 + 3*b*sinh(3*a)*Chi(3*b*x**2)/8 + 3*b*cosh(a)*Shi(b*x**2)/8 + 3*b*cosh(3*a)*Shi(3*b*x**2)/8 - 3*cosh(a + b*x**2)/(8*x**2) - cosh(3*a + 3*b*x**2)/(8*x**2),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*x**2)**7,
        variable=x,
        num_steps=3,
        integral=sinh(a + b*x**2)**7/(14*b) + 3*sinh(a + b*x**2)**5/(10*b) + sinh(a + b*x**2)**3/(2*b) + sinh(a + b*x**2)/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(x**3),
        variable=x,
        num_steps=2,
        integral=sinh(x**3)/3,
    ),
    RubiTestSuiteCase(
        integrand=cosh(x**(-5))/x**6,
        variable=x,
        num_steps=2,
        integral=-sinh(x**(-5))/5,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x),
        variable=x,
        num_steps=5,
        integral=-b*sinh(a)*Chi(b/x) - b*cosh(a)*Shi(b/x) + x*cosh(a + b/x),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x)/x,
        variable=x,
        num_steps=3,
        integral=-sinh(a)*Shi(b/x) - cosh(a)*Chi(b/x),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x)/x**2,
        variable=x,
        num_steps=2,
        integral=-sinh(a + b/x)/b,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x)/x**3,
        variable=x,
        num_steps=3,
        integral=-sinh(a + b/x)/(b*x) + cosh(a + b/x)/b**2,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x)/x**4,
        variable=x,
        num_steps=4,
        integral=-sinh(a + b/x)/(b*x**2) + 2*cosh(a + b/x)/(b**2*x) - 2*sinh(a + b/x)/b**3,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x**2),
        variable=x,
        num_steps=5,
        integral=-sqrt(pi)*sqrt(b)*exp(a)*erfi(sqrt(b)/x)/2 + sqrt(pi)*sqrt(b)*exp(-a)*erf(sqrt(b)/x)/2 + x*cosh(a + b/x**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x**2)/x,
        variable=x,
        num_steps=3,
        integral=-sinh(a)*Shi(b/x**2)/2 - cosh(a)*Chi(b/x**2)/2,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x**2)/x**2,
        variable=x,
        num_steps=4,
        integral=-sqrt(pi)*exp(a)*erfi(sqrt(b)/x)/(4*sqrt(b)) - sqrt(pi)*exp(-a)*erf(sqrt(b)/x)/(4*sqrt(b)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x**2)/x**3,
        variable=x,
        num_steps=2,
        integral=-sinh(a + b/x**2)/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b/x**2)/x**4,
        variable=x,
        num_steps=5,
        integral=-sinh(a + b/x**2)/(2*b*x) + sqrt(pi)*exp(a)*erfi(sqrt(b)/x)/(8*b**(sympy.S(3)/2)) - sqrt(pi)*exp(-a)*erf(sqrt(b)/x)/(8*b**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n),
        variable=x,
        num_steps=3,
        integral=-x*exp(a)*uppergamma(1/n, -b*x**n)/(2*n*(-b*x**n)**(1/n)) - x*exp(-a)*uppergamma(1/n, b*x**n)/(2*n*(b*x**n)**(1/n)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n)/x,
        variable=x,
        num_steps=3,
        integral=sinh(a)*Shi(b*x**n)/n + cosh(a)*Chi(b*x**n)/n,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n)**2,
        variable=x,
        num_steps=5,
        integral=-2**(-2 - 1/n)*x*exp(2*a)*uppergamma(1/n, -2*b*x**n)/(n*(-b*x**n)**(1/n)) - 2**(-2 - 1/n)*x*exp(-2*a)*uppergamma(1/n, 2*b*x**n)/(n*(b*x**n)**(1/n)) + x/2,
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n)**2/x,
        variable=x,
        num_steps=5,
        integral=log(x)/2 + sinh(2*a)*Shi(2*b*x**n)/(2*n) + cosh(2*a)*Chi(2*b*x**n)/(2*n),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n)**3,
        variable=x,
        num_steps=8,
        integral=-3*x*exp(a)*uppergamma(1/n, -b*x**n)/(8*n*(-b*x**n)**(1/n)) - 3*x*exp(-a)*uppergamma(1/n, b*x**n)/(8*n*(b*x**n)**(1/n)) - x*exp(3*a)*uppergamma(1/n, -3*b*x**n)/(8*3**(1/n)*n*(-b*x**n)**(1/n)) - x*exp(-3*a)*uppergamma(1/n, 3*b*x**n)/(8*3**(1/n)*n*(b*x**n)**(1/n)),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*x**n)**3/x,
        variable=x,
        num_steps=8,
        integral=3*sinh(a)*Shi(b*x**n)/(4*n) + sinh(3*a)*Shi(3*b*x**n)/(4*n) + 3*cosh(a)*Chi(b*x**n)/(4*n) + cosh(3*a)*Chi(3*b*x**n)/(4*n),
    ),
    RubiTestSuiteCase(
        integrand=(b*cosh(c + d*x**n))**p*(e*x)**m,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((b*cosh(c + d*x**n))**p*(e*x)**m, x),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**m*(a + b*cosh(c + d*x**n))**p,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((e*x)**m*(a + b*cosh(c + d*x**n))**p, x),
    ),
    RubiTestSuiteCase(
        integrand=(b*cosh(c + d*x**n))**p*(e*x)**(n - 1),
        variable=x,
        num_steps=3,
        integral=-(b*cosh(c + d*x**n))**(p + 1)*(e*x)**n*sinh(c + d*x**n)*hyper((sympy.S.Half, p/2 + sympy.S.Half), (p/2 + sympy.S(3)/2,), cosh(c + d*x**n)**2)/(b*d*e*n*x**n*sqrt(-sinh(c + d*x**n)**2)*(p + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(b*cosh(c + d*x**n))**p*(e*x)**(2*n - 1),
        variable=x,
        num_steps=1,
        integral=(e*x)**(2*n)*sympy.Function('Unintegrable')(x**(2*n - 1)*(b*cosh(c + d*x**n))**p, x)/(e*x**(2*n)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(n - 1)*(a + b*cosh(c + d*x**n))**p,
        variable=x,
        num_steps=5,
        integral=sqrt(2)*(e*x)**n*(a + b*cosh(c + d*x**n))**p*sinh(c + d*x**n)*appellf1(sympy.S.Half, sympy.S.Half, -p, sympy.S(3)/2, sympy.S.Half - cosh(c + d*x**n)/2, b*(1 - cosh(c + d*x**n))/(a + b))/(d*e*n*x**n*((a + b*cosh(c + d*x**n))/(a + b))**p*sqrt(cosh(c + d*x**n) + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(2*n - 1)*(a + b*cosh(c + d*x**n))**p,
        variable=x,
        num_steps=1,
        integral=(e*x)**(2*n)*sympy.Function('Unintegrable')(x**(2*n - 1)*(a + b*cosh(c + d*x**n))**p, x)/(e*x**(2*n)),
    ),
    RubiTestSuiteCase(
        integrand=x**m*cosh(a + b*x**n),
        variable=x,
        num_steps=3,
        integral=-x**(m + 1)*exp(a)*uppergamma((m + 1)/n, -b*x**n)/(2*n*(-b*x**n)**((m + 1)/n)) - x**(m + 1)*exp(-a)*uppergamma((m + 1)/n, b*x**n)/(2*n*(b*x**n)**((m + 1)/n)),
    ),
    RubiTestSuiteCase(
        integrand=x**m*cosh(a + b*x**n)**2,
        variable=x,
        num_steps=5,
        integral=x**(m + 1)/(2*m + 2) - x**(m + 1)*exp(2*a)*uppergamma((m + 1)/n, -2*b*x**n)/(2**((m + 2*n + 1)/n)*n*(-b*x**n)**((m + 1)/n)) - x**(m + 1)*exp(-2*a)*uppergamma((m + 1)/n, 2*b*x**n)/(2**((m + 2*n + 1)/n)*n*(b*x**n)**((m + 1)/n)),
    ),
    RubiTestSuiteCase(
        integrand=x**m*cosh(a + b*x**n)**3,
        variable=x,
        num_steps=8,
        integral=-3*x**(m + 1)*exp(a)*uppergamma((m + 1)/n, -b*x**n)/(8*n*(-b*x**n)**((m + 1)/n)) - 3*x**(m + 1)*exp(-a)*uppergamma((m + 1)/n, b*x**n)/(8*n*(b*x**n)**((m + 1)/n)) - x**(m + 1)*exp(3*a)*uppergamma((m + 1)/n, -3*b*x**n)/(8*3**((m + 1)/n)*n*(-b*x**n)**((m + 1)/n)) - x**(m + 1)*exp(-3*a)*uppergamma((m + 1)/n, 3*b*x**n)/(8*3**((m + 1)/n)*n*(b*x**n)**((m + 1)/n)),
    ),
    RubiTestSuiteCase(
        integrand=x**(-n - 1)*cosh(a + b*x**n),
        variable=x,
        num_steps=5,
        integral=b*sinh(a)*Chi(b*x**n)/n + b*cosh(a)*Shi(b*x**n)/n - cosh(a + b*x**n)/(n*x**n),
    ),
    RubiTestSuiteCase(
        integrand=x**(-n - 1)*cosh(a + b*x**n)**2,
        variable=x,
        num_steps=7,
        integral=b*sinh(2*a)*Chi(2*b*x**n)/n + b*cosh(2*a)*Shi(2*b*x**n)/n - cosh(2*a + 2*b*x**n)/(2*n*x**n) - 1/(2*n*x**n),
    ),
    RubiTestSuiteCase(
        integrand=x**(-n - 1)*cosh(a + b*x**n)**3,
        variable=x,
        num_steps=12,
        integral=3*b*sinh(a)*Chi(b*x**n)/(4*n) + 3*b*sinh(3*a)*Chi(3*b*x**n)/(4*n) + 3*b*cosh(a)*Shi(b*x**n)/(4*n) + 3*b*cosh(3*a)*Shi(3*b*x**n)/(4*n) - 3*cosh(a + b*x**n)/(4*n*x**n) - cosh(3*a + 3*b*x**n)/(4*n*x**n),
    ),
    RubiTestSuiteCase(
        integrand=x**(n/2 - 1)*cosh(a + b*x**n),
        variable=x,
        num_steps=4,
        integral=sqrt(pi)*exp(a)*erfi(sqrt(b)*x**(n/2))/(2*sqrt(b)*n) + sqrt(pi)*exp(-a)*erf(sqrt(b)*x**(n/2))/(2*sqrt(b)*n),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh((a + b*x)**2),
        variable=x,
        num_steps=12,
        integral=sqrt(pi)*a**2*erf(a + b*x)/(4*b**3) + sqrt(pi)*a**2*erfi(a + b*x)/(4*b**3) - a*sinh((a + b*x)**2)/b**3 + (a + b*x)*sinh((a + b*x)**2)/(2*b**3) + sqrt(pi)*erf(a + b*x)/(8*b**3) - sqrt(pi)*erfi(a + b*x)/(8*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh((a + b*x)**2),
        variable=x,
        num_steps=8,
        integral=-sqrt(pi)*a*erf(a + b*x)/(4*b**2) - sqrt(pi)*a*erfi(a + b*x)/(4*b**2) + sinh((a + b*x)**2)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh((a + b*x)**2),
        variable=x,
        num_steps=4,
        integral=sqrt(pi)*erf(a + b*x)/(4*b) + sqrt(pi)*erfi(a + b*x)/(4*b),
    ),
    RubiTestSuiteCase(
        integrand=cosh((a + b*x)**2)/x,
        variable=x,
        num_steps=1,
        integral=b*sympy.Function('CannotIntegrate')(cosh((a + b*x)**2)/(b*x), x),
    ),
    RubiTestSuiteCase(
        integrand=cosh((a + b*x)**2)/x**2,
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')(cosh((a + b*x)**2)/x**2, x),
        alternative_integral=b**2*sympy.Function('CannotIntegrate')(cosh((a + b*x)**2)/(b**2*x**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(a + b*sqrt(c + d*x)),
        variable=x,
        num_steps=16,
        integral=2*c**2*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b*d**3) - 4*c*(c + d*x)**(sympy.S(3)/2)*sinh(a + b*sqrt(c + d*x))/(b*d**3) + 2*(c + d*x)**(sympy.S(5)/2)*sinh(a + b*sqrt(c + d*x))/(b*d**3) - 2*c**2*cosh(a + b*sqrt(c + d*x))/(b**2*d**3) + 12*c*(c + d*x)*cosh(a + b*sqrt(c + d*x))/(b**2*d**3) - 10*(c + d*x)**2*cosh(a + b*sqrt(c + d*x))/(b**2*d**3) - 24*c*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b**3*d**3) + 40*(c + d*x)**(sympy.S(3)/2)*sinh(a + b*sqrt(c + d*x))/(b**3*d**3) + 24*c*cosh(a + b*sqrt(c + d*x))/(b**4*d**3) - (120*c + 120*d*x)*cosh(a + b*sqrt(c + d*x))/(b**4*d**3) + 240*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b**5*d**3) - 240*cosh(a + b*sqrt(c + d*x))/(b**6*d**3),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*sqrt(c + d*x)),
        variable=x,
        num_steps=10,
        integral=-2*c*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b*d**2) + 2*(c + d*x)**(sympy.S(3)/2)*sinh(a + b*sqrt(c + d*x))/(b*d**2) + 2*c*cosh(a + b*sqrt(c + d*x))/(b**2*d**2) - (6*c + 6*d*x)*cosh(a + b*sqrt(c + d*x))/(b**2*d**2) + 12*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b**3*d**2) - 12*cosh(a + b*sqrt(c + d*x))/(b**4*d**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*sqrt(c + d*x)),
        variable=x,
        num_steps=4,
        integral=2*sqrt(c + d*x)*sinh(a + b*sqrt(c + d*x))/(b*d) - 2*cosh(a + b*sqrt(c + d*x))/(b**2*d),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*sqrt(c + d*x))/x,
        variable=x,
        num_steps=10,
        integral=sinh(a - b*sqrt(c))*Shi(b*(sqrt(c) + sqrt(c + d*x))) - sinh(a + b*sqrt(c))*Shi(b*(sqrt(c) - sqrt(c + d*x))) + cosh(a - b*sqrt(c))*Chi(b*(sqrt(c) + sqrt(c + d*x))) + cosh(a + b*sqrt(c))*Chi(b*(sqrt(c) - sqrt(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*sqrt(c + d*x))/x**2,
        variable=x,
        num_steps=11,
        integral=-b*d*sinh(a - b*sqrt(c))*Chi(b*(sqrt(c) + sqrt(c + d*x)))/(2*sqrt(c)) + b*d*sinh(a + b*sqrt(c))*Chi(b*(sqrt(c) - sqrt(c + d*x)))/(2*sqrt(c)) - b*d*cosh(a - b*sqrt(c))*Shi(b*(sqrt(c) + sqrt(c + d*x)))/(2*sqrt(c)) - b*d*cosh(a + b*sqrt(c))*Shi(b*(sqrt(c) - sqrt(c + d*x)))/(2*sqrt(c)) - cosh(a + b*sqrt(c + d*x))/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*cosh(a + b*(c + d*x)**(sympy.S(1)/3)),
        variable=x,
        num_steps=23,
        integral=3*c**2*(c + d*x)**(sympy.S(2)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d**3) - 6*c*(c + d*x)**(sympy.S(5)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d**3) + 3*(c + d*x)**(sympy.S(8)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d**3) - 6*c**2*(c + d*x)**(sympy.S(1)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d**3) + 30*c*(c + d*x)**(sympy.S(4)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d**3) - 24*(c + d*x)**(sympy.S(7)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d**3) + 6*c**2*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d**3) - 120*c*(c + d*x)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d**3) + 168*(c + d*x)**2*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d**3) + 360*c*(c + d*x)**(sympy.S(2)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**4*d**3) - 1008*(c + d*x)**(sympy.S(5)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**4*d**3) - 720*c*(c + d*x)**(sympy.S(1)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**5*d**3) + 5040*(c + d*x)**(sympy.S(4)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**5*d**3) + 720*c*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**6*d**3) - (20160*c + 20160*d*x)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**6*d**3) + 60480*(c + d*x)**(sympy.S(2)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**7*d**3) - 120960*(c + d*x)**(sympy.S(1)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**8*d**3) + 120960*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**9*d**3),
    ),
    RubiTestSuiteCase(
        integrand=x*cosh(a + b*(c + d*x)**(sympy.S(1)/3)),
        variable=x,
        num_steps=13,
        integral=-3*c*(c + d*x)**(sympy.S(2)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d**2) + 3*(c + d*x)**(sympy.S(5)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d**2) + 6*c*(c + d*x)**(sympy.S(1)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d**2) - 15*(c + d*x)**(sympy.S(4)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d**2) - 6*c*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d**2) + (60*c + 60*d*x)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d**2) - 180*(c + d*x)**(sympy.S(2)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**4*d**2) + 360*(c + d*x)**(sympy.S(1)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**5*d**2) - 360*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**6*d**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*(c + d*x)**(sympy.S(1)/3)),
        variable=x,
        num_steps=5,
        integral=3*(c + d*x)**(sympy.S(2)/3)*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b*d) - 6*(c + d*x)**(sympy.S(1)/3)*cosh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**2*d) + 6*sinh(a + b*(c + d*x)**(sympy.S(1)/3))/(b**3*d),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*(c + d*x)**(sympy.S(1)/3))/x,
        variable=x,
        num_steps=13,
        integral=-sinh(a + b*c**(sympy.S(1)/3))*Shi(b*(c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3))) + sinh(a - (-1)**(sympy.S(1)/3)*b*c**(sympy.S(1)/3))*Shi(b*((-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3) + (c + d*x)**(sympy.S(1)/3))) - sinh(a + (-1)**(sympy.S(2)/3)*b*c**(sympy.S(1)/3))*Shi(b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3))) + cosh(a + b*c**(sympy.S(1)/3))*Chi(b*(c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3))) + cosh(a - (-1)**(sympy.S(1)/3)*b*c**(sympy.S(1)/3))*Chi(b*((-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3) + (c + d*x)**(sympy.S(1)/3))) + cosh(a + (-1)**(sympy.S(2)/3)*b*c**(sympy.S(1)/3))*Chi(-b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3))),
    ),
    RubiTestSuiteCase(
        integrand=cosh(a + b*(c + d*x)**(sympy.S(1)/3))/x**2,
        variable=x,
        num_steps=14,
        integral=b*d*sinh(a + b*c**(sympy.S(1)/3))*Chi(b*(c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) - (-1)**(sympy.S(1)/3)*b*d*sinh(a - (-1)**(sympy.S(1)/3)*b*c**(sympy.S(1)/3))*Chi(b*((-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3) + (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) + (-1)**(sympy.S(2)/3)*b*d*sinh(a + (-1)**(sympy.S(2)/3)*b*c**(sympy.S(1)/3))*Chi(-b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) - b*d*cosh(a + b*c**(sympy.S(1)/3))*Shi(b*(c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) - (-1)**(sympy.S(1)/3)*b*d*cosh(a - (-1)**(sympy.S(1)/3)*b*c**(sympy.S(1)/3))*Shi(b*((-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3) + (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) - (-1)**(sympy.S(2)/3)*b*d*cosh(a + (-1)**(sympy.S(2)/3)*b*c**(sympy.S(1)/3))*Shi(b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3) - (c + d*x)**(sympy.S(1)/3)))/(3*c**(sympy.S(2)/3)) - cosh(a + b*(c + d*x)**(sympy.S(1)/3))/x,
    ),
]
