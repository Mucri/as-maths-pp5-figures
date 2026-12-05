import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 4
FOLD = "p2-lesson04-factor-remainder-theorems"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 4.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.1 Algebra", num="2.1", page="23",
    rows=[("use the factor theorem and the remainder theorem.",
           "e.g. to find factors and remainders, solve polynomial equations or evaluate unknown coefficients.<br /><br />Including factors of the form (ax + b) in which the coefficient of x is not unity, and including calculation of remainders.")],
    extra_note="This lesson covers the third bullet of Section 2.1 and completes the topic. The modulus bullet was Lessons 1 and 2, and polynomial division was Lesson 3.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["Lesson 3: dividing a polynomial by a linear polynomial, and the identity f(x) ≡ d(x)q(x) + r(x)",
        "factorising and solving quadratic equations (Paper 1, Section 1.1)",
        "function notation, such as f(−2) for the value of f(x) at x = −2 (Paper 1, Section 1.2)",
        "solving a pair of linear simultaneous equations (IGCSE)"]))

intro = card(h2("Introduction") +
    p("Long division always works, but it is slow. Suppose you only want the <em>remainder</em> when a polynomial is divided by x − 1. There is a shortcut: substitute x = 1. This lesson explains why, and turns the shortcut into two theorems.") +
    p("The <strong>remainder theorem</strong> finds a remainder with one substitution. The <strong>factor theorem</strong>, its special case, tells you that a substitution giving zero has found a factor. Together they let you factorise cubics, solve cubic equations and find unknown coefficients in a polynomial from given conditions.") +
    p("This is the last lesson of Topic 2.1, so it ends with Key Terms for the whole topic."))

s1 = card(h2("1. The Remainder Theorem") +
    p("Divide f(x) by (x − a). The remainder is a constant R, so f(x) ≡ (x − a)q(x) + R. Put x = a: the first term vanishes, leaving f(a) = R.") +
    formula("The remainder when f(x) is divided by (x − a) is f(a).",
            "More generally, the remainder when f(x) is divided by (ax + b) is f(−b/a), the value of x that makes the divisor zero. Not in the MF19 formula list: learn both.") +
    fig("fig4-1-remainder-value.png", 1, "On the graph of y = f(x), the remainder on dividing by (x − a) is simply the height of the curve at x = a.",
        "Graph of y = 2x cubed + 3x squared - 11x - 6 with the points (1, -12) and (-2, 12) marked, and dashed lines down to the x-axis.") +
    worked(1, p("f(x) = 2x<sup>3</sup> + 3x<sup>2</sup> − 11x − 6. Find the remainder when f(x) is divided by (a) (x − 1), (b) (x + 2), (c) (2x − 1)."),
           p("(a) x − 1 = 0 when x = 1: f(1) = 2 + 3 − 11 − 6 = <strong>−12</strong>.") +
           p("(b) x + 2 = 0 when x = −2: f(−2) = −16 + 12 + 22 − 6 = <strong>12</strong>.") +
           p("(c) 2x − 1 = 0 when x = 1/2: f(1/2) = 2(1/8) + 3(1/4) − 11/2 − 6 = 1/4 + 3/4 − 11/2 − 6 = <strong>−21/2</strong>.") +
           p("Check (a) by long division: f(x) = (x − 1)(2x<sup>2</sup> + 5x − 6) − 12.", "color:#4A5568;")) +
    note("Take care", "For a divisor such as (2x − 1), substitute x = 1/2, not x = 1 or x = 2. Find the value of x that makes the divisor zero."))

s2 = card(h2("2. The Factor Theorem") +
    p("If the remainder is zero, the divisor is a factor. This special case of the remainder theorem is the factor theorem.") +
    formula("(x − a) is a factor of f(x) ⇔ f(a) = 0",
            "and (ax + b) is a factor of f(x) ⇔ f(−b/a) = 0. Not in the MF19 formula list: learn it.") +
    worked(2, p("Show that (2x − 1) is a factor of f(x) = 2x<sup>3</sup> + 3x<sup>2</sup> − 8x + 3, and hence factorise f(x) completely."),
           p("f(1/2) = 2(1/8) + 3(1/4) − 8(1/2) + 3 = 1/4 + 3/4 − 4 + 3 = 0, so by the factor theorem <strong>(2x − 1) is a factor</strong>.") +
           p("Divide (or compare coefficients): 2x<sup>3</sup> + 3x<sup>2</sup> − 8x + 3 = (2x − 1)(x<sup>2</sup> + 2x − 3).") +
           p("Factorise the quadratic: x<sup>2</sup> + 2x − 3 = (x + 3)(x − 1). So <strong>f(x) = (2x − 1)(x + 3)(x − 1)</strong>.") +
           p("Check: f(1) = 2 + 3 − 8 + 3 = 0 and f(−3) = −54 + 27 + 24 + 3 = 0.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Show that&rdquo; needs the working and a conclusion. Write the substitution in full, show that it equals 0, and finish with &ldquo;so (2x − 1) is a factor&rdquo;."))

s3 = card(h2("3. Finding Unknown Coefficients") +
    p("Each piece of information gives an equation: a factor (x − a) gives f(a) = 0, and a remainder R on division by (x − a) gives f(a) = R. Two unknowns need two conditions, giving simultaneous equations.") +
    worked(3, p("f(x) = x<sup>3</sup> + ax<sup>2</sup> + bx − 6. It is given that (x − 2) is a factor of f(x), and that the remainder is −8 when f(x) is divided by (x − 1). Find a and b."),
           p("Factor (x − 2): f(2) = 8 + 4a + 2b − 6 = 0, so 4a + 2b = −2, which is <strong>2a + b = −1</strong>.") +
           p("Remainder −8 on division by (x − 1): f(1) = 1 + a + b − 6 = −8, so <strong>a + b = −3</strong>.") +
           p("Subtracting: a = 2, then b = −5. So <strong>a = 2, b = −5</strong>.") +
           p("Check: f(x) = x<sup>3</sup> + 2x<sup>2</sup> − 5x − 6 = (x − 2)(x + 1)(x + 3), and f(1) = −8.", "color:#4A5568;")))

s4 = card(h2("4. Factorising and Solving Cubics") +
    p("To find a first factor of a cubic with integer coefficients, try values of x that divide the constant term (and, if the leading coefficient is not 1, simple fractions). Once f(a) = 0, divide by (x − a) and factorise the quadratic quotient.") +
    table(["Step", "What to do"], [
        ["1", "Try x = ±1, ±2, ±3, … (factors of the constant term) until f(a) = 0."],
        ["2", "Divide f(x) by (x − a), or compare coefficients, to get a quadratic."],
        ["3", "Factorise the quadratic (or use the quadratic formula)."],
        ["4", "Write the full factorisation, then the roots."]]) +
    worked(4, p("Solve the equation 2x<sup>3</sup> + 3x<sup>2</sup> − 11x − 6 = 0."),
           p("Let f(x) = 2x<sup>3</sup> + 3x<sup>2</sup> − 11x − 6. Try factors of 6: f(1) = −12, f(−1) = 6, f(2) = 16 + 12 − 22 − 6 = 0. So (x − 2) is a factor.") +
           p("Divide: f(x) = (x − 2)(2x<sup>2</sup> + 7x + 3) = (x − 2)(2x + 1)(x + 3).") +
           p("So <strong>x = 2, x = −1/2 or x = −3</strong>.") +
           p("Check: the graph in Figure 4.2 crosses the x-axis at exactly these three values.", "color:#4A5568;")) +
    fig("fig4-2-roots.png", 2, "y = (x − 2)(2x + 1)(x + 3) crosses the x-axis at the three roots. Its y-intercept is the constant term, −6.",
        "Graph of the cubic y = (x - 2)(2x + 1)(x + 3) crossing the x-axis at -3, -1/2 and 2, with y-intercept (0, -6)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;To find the remainder when f(x) is divided by (x + 2), work out f(2).&rdquo;",
     "Use the value of x that makes the divisor zero: x + 2 = 0 when x = −2, so the remainder is <strong>f(−2)</strong>. For (2x − 1) it is f(1/2)."),
    ("&ldquo;f(3) = 0, so (x + 3) is a factor.&rdquo;",
     "f(3) = 0 means x = 3 is a root, so the factor is <strong>(x − 3)</strong>. The factor and the root have opposite signs.")])

apps = applications([
    ("Designing an open box", "Squares of side x cm are cut from a 30 cm by 20 cm sheet to make a box of volume V = x(30 − 2x)(20 − 2x). Finding when V = 1000 needs the roots of a cubic, which the factor theorem helps find."),
    ("Engineering stability", "In control engineering, a system is stable when every root of its characteristic polynomial has a negative real part. Factorising the polynomial finds those roots."),
    ("Fast evaluation by computer", "Computers evaluate polynomials by Horner's method, which is the same arithmetic as dividing by (x \u2212 a): the remainder it produces is f(a), exactly as the remainder theorem says."),
    ("Curve fitting", "If a cubic model must pass through given points, each point gives an equation in the unknown coefficients, exactly as in Section 3.")])

summ = summary([
    "<strong>Remainder theorem:</strong> dividing f(x) by (x − a) leaves remainder f(a); dividing by (ax + b) leaves f(−b/a).",
    "<strong>Factor theorem:</strong> (x − a) is a factor of f(x) if and only if f(a) = 0; (ax + b) is a factor if and only if f(−b/a) = 0.",
    "Each factor or remainder condition gives one equation; two unknowns need two conditions.",
    "To solve a cubic: find one root by trial, divide, factorise the quadratic, then list all roots.",
    "A root x = a corresponds to the factor (x − a)."])

terms = key_terms("2.1: Algebra", [
    ["Modulus, |x|", "The size of x without its sign: x if x ≥ 0 and −x if x &lt; 0."],
    ["Vertex", "The corner of the V-shaped graph y = |ax + b|, at (−b/a, 0)."],
    ["Critical value", "A value where the two sides of an inequality are equal; it splits the number line into regions to test."],
    ["Polynomial", "A sum of terms in non-negative integer powers of x, such as 2x<sup>3</sup> − x + 5."],
    ["Degree (order)", "The highest power of x in a polynomial."],
    ["Divisor, quotient, remainder", "In f(x) ≡ d(x)q(x) + r(x): d(x) is the divisor, q(x) the quotient and r(x) the remainder, with degree less than d(x)."],
    ["Identity, ≡", "An equation true for every value of x."],
    ["Factor", "A polynomial that divides f(x) with remainder zero."],
    ["Root", "A value of x for which f(x) = 0."],
    ["Remainder theorem", "The remainder when f(x) is divided by (x − a) is f(a)."],
    ["Factor theorem", "(x − a) is a factor of f(x) if and only if f(a) = 0."]])

prac = practice([
    (p("Find the remainder when x<sup>3</sup> − 2x<sup>2</sup> + 5 is divided by (a) (x − 1), (b) (2x − 1)."),
     "(a) 4 &nbsp; (b) 37/8"),
    (p("Show that (x + 2) is a factor of x<sup>3</sup> − 7x − 6, and hence solve the equation x<sup>3</sup> − 7x − 6 = 0."),
     "x = −2, x = −1 or x = 3"),
    (p("Show that (3x − 2) is a factor of 3x<sup>3</sup> − 2x<sup>2</sup> − 12x + 8, and hence solve 3x<sup>3</sup> − 2x<sup>2</sup> − 12x + 8 = 0."),
     "x = 2/3, x = 2 or x = −2"),
    (p("f(x) = 2x<sup>3</sup> + ax<sup>2</sup> + bx − 4. It is given that (x + 2) is a factor of f(x), and that the remainder is 9 when f(x) is divided by (x − 1). Find a and b, and hence factorise f(x) completely."),
     "a = 7, b = 4; &nbsp;f(x) = (x + 2)<sup>2</sup>(2x − 1)"),
    (p("Factorise f(x) = 2x<sup>3</sup> − x<sup>2</sup> − 8x + 4 completely. Hence solve the equation 2(2<sup>3y</sup>) − 2<sup>2y</sup> − 8(2<sup>y</sup>) + 4 = 0."),
     "f(x) = (2x − 1)(x − 2)(x + 2); &nbsp;y = 1 or y = −1")])

book = bookrefs([
    dict(section="Chapter 1 Algebra: &ldquo;Solution of polynomial equations&rdquo;, the factor theorem", pages="8&ndash;12",
         examples="Example 1.5 (page 8); Examples 1.6&ndash;1.7 (pages 10&ndash;11); Examples 1.8&ndash;1.9 (page 12)",
         keypoints="Chapter 1 Key Point 3 (page 22)", exercise="Exercise 1B (pages 14&ndash;16)"),
    dict(section="Chapter 1 Algebra: the remainder theorem", pages="12&ndash;14",
         examples="Examples 1.10&ndash;1.11 (page 13); Example 1.12 (page 14)",
         keypoints="Chapter 1 Key Point 4 (page 22)", exercise="Exercise 1B (pages 14&ndash;16)")])
res = resources(book, "2.1", "23")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 2.1 Quiz: Algebra",
                     "Test yourself on the modulus function, polynomial division and the factor and remainder theorems before moving on to logarithms in Lesson 5.")]
HTML = lesson(N, "The Factor and Remainder Theorems", "Topic 2.1: Algebra &middot; Lesson 4", parts)
