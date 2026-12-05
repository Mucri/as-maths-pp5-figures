import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 1
FOLD = "p2-lesson01-modulus-function"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 1.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.1 Algebra", num="2.1", page="23",
    rows=[("understand the meaning of |x|, sketch the graph of y = |ax + b| and use relations such as |a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup> and |x – a| &lt; b ⇔ a – b &lt; x &lt; a + b when solving equations and inequalities",
           "Graphs of y = |f(x)| and y = f(|x|) for non-linear functions f are not included.<br /><br />e.g. |3x – 2| = |2x + 7|, 2x + 5 &lt; |x + 1|")],
    extra_note="This lesson covers the meaning of |x| and the graph of y = |ax + b|. Using the relations to solve equations and inequalities is Lesson 2. The other two bullets of Section 2.1 (polynomial division, and the factor and remainder theorems) are Lessons 3 and 4.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["straight lines y = mx + c: gradient, intercepts and sketching (IGCSE and Paper 1)",
        "the transformations y = f(x) + a, y = f(x + a), y = af(x) and y = f(ax) (Paper 1, Section 1.2)",
        "solving linear equations and inequalities, and using a number line (IGCSE; syllabus prior knowledge, page 18)",
        "the fact that the solutions of f(x) = g(x) are the x-coordinates where the graphs y = f(x) and y = g(x) meet (Paper 1)"]))

intro = card(h2("Introduction") +
    p("A bus leaves a stop and drives 3 km east, then 5 km west. It finishes 2 km <em>west</em> of the stop, but it has travelled 8 km. The first answer keeps track of direction; the second throws direction away and keeps only size. The <strong>modulus</strong> is the mathematical tool that throws the sign away.") +
    p("In this lesson you will learn exactly what |x| means, how to remove a modulus sign by splitting into cases, and how to sketch graphs such as y = |2x − 3|. These graphs are always V shapes, and the corner of the V tells you almost everything about them.") +
    p("Finally, you will use the V shape to count how many solutions an equation has <em>before</em> doing any algebra. This habit saves time and stops you accepting answers that cannot be right, which is the main skill needed in Lesson 2."))

s1 = card(h2("1. What |x| Means") +
    p("The modulus of a number is its size without its sign: |5| = 5 and |−5| = 5. On the number line, |x| is the <strong>distance of x from 0</strong>, and |a − b| is the <strong>distance between a and b</strong>.") +
    fig("fig1-1-distance.png", 1, "A modulus is a distance, so it is never negative. |a − b| is the gap between a and b, measured either way.",
        "Two number lines from -5 to 5. The first shows bars of length 3 from -3 to 0 and of length 4 from 0 to 4, labelled |-3| = 3 and |4| = 4. The second shows a bar from 1 to 5 labelled |5 - 1| = |1 - 5| = 4.") +
    formula("|x| = x if x ≥ 0, &nbsp;&nbsp; |x| = −x if x &lt; 0",
            "So |x| ≥ 0 for every real x. Equivalent forms: |x| = √(x<sup>2</sup>) and |x|<sup>2</sup> = x<sup>2</sup>. This definition is not in the MF19 formula list: learn it.") +
    p("The line &ldquo;|x| = −x if x &lt; 0&rdquo; often looks wrong at first, because −x looks negative. It is not: if x = −4 then −x = 4. The minus sign is exactly what removes the negative.") +
    p("To remove the modulus from an expression, <strong>split where the inside is zero</strong>. For example, 3x − 6 = 0 when x = 2, so") +
    formula("|3x − 6| = 3x − 6 for x ≥ 2, &nbsp;&nbsp; |3x − 6| = 6 − 3x for x &lt; 2") +
    table(["Rule", "Example", "Comment"], [
        ["|ab| = |a||b|", "|−3 × 4| = 3 × 4 = 12", "A product splits."],
        ["|a/b| = |a|/|b|, b ≠ 0", "|−6/2| = 6/2 = 3", "A quotient splits."],
        ["|a − b| = |b − a|", "|2 − 7| = |7 − 2| = 5", "Distance does not depend on direction."],
        ["|a + b| ≤ |a| + |b|", "|3 + (−5)| = 2, but 3 + 5 = 8", "A sum does <strong>not</strong> split."]]) +
    worked(1, p("(a) Evaluate |−4|, |3 − 7| and |√2 − 2|, giving the last in exact form.") +
              p("(b) Write |3x − 6| without a modulus sign, and use your answer to evaluate it at x = −1 and x = 5."),
           p("(a) |−4| = <strong>4</strong> and |3 − 7| = |−4| = <strong>4</strong>.") +
           p("√2 ≈ 1.414 &lt; 2, so √2 − 2 is negative. Then |√2 − 2| = −(√2 − 2) = <strong>2 − √2</strong>.") +
           p("(b) The inside is zero at x = 2. For x ≥ 2, |3x − 6| = 3x − 6; for x &lt; 2, |3x − 6| = 6 − 3x.") +
           p("x = −1 &lt; 2: 6 − 3(−1) = <strong>9</strong>. &nbsp; x = 5 ≥ 2: 3(5) − 6 = <strong>9</strong>.") +
           p("Check: |−9| = 9 and |9| = 9. Both values of x are 3 units from 2, which is why they give the same answer.", "color:#4A5568;")) +
    note("Take care", "In an &ldquo;exact&rdquo; question, 0.586 for |√2 − 2| does not earn the mark. Decide the sign of the inside first, then remove the modulus."))

s2 = card(h2("2. Sketching y = |ax + b|") +
    p("Start from the straight line y = ax + b. Where the line is above the x-axis, |ax + b| = ax + b and nothing changes. Where it is below, |ax + b| = −(ax + b): that part is <strong>reflected in the x-axis</strong>.") +
    formula("y = |ax + b| is a V shape with vertex (−b/a, 0)",
            "The y-intercept is (0, |b|). The arms have gradients −|a| and +|a|, and the graph is symmetrical about the line x = −b/a.") +
    fig("fig1-2-reflect.png", 2, "The part of y = 2x − 3 below the x-axis (dashed) is reflected upwards. The result is a V with its vertex at (1.5, 0).",
        "Graph of the dashed line y = 2x - 3 and the V-shaped graph y = |2x - 3|. Orange arrows show points below the x-axis reflected upwards. The vertex (1.5, 0) and the points (0, 3) and (3, 3) are marked.") +
    p("A sketch needs three things: the <strong>vertex</strong> on the x-axis, the <strong>y-intercept</strong>, and a V with <strong>straight arms</strong> and a sharp corner. Symmetry gives a free extra point: (0, 3) is 1.5 units left of the vertex, so (3, 3) is on the graph too.") +
    worked(2, p("Sketch the graph of y = |2x − 3|, stating the coordinates of the points where it meets the axes. Find the values of x for which y = 5."),
           p("<strong>Vertex:</strong> 2x − 3 = 0 when x = 1.5, so the vertex is <strong>(1.5, 0)</strong>.") +
           p("<strong>y-intercept:</strong> x = 0 gives y = |−3| = 3, so <strong>(0, 3)</strong>. Draw the V through these points, as in Figure 1.2.") +
           p("<strong>y = 5:</strong> on the right arm, 2x − 3 = 5 gives x = 4. On the left arm, 3 − 2x = 5 gives x = −1. So <strong>x = 4 or x = −1</strong>.") +
           p("Check: 4 and −1 are each 2.5 units from the vertex x = 1.5, as symmetry requires.", "color:#4A5568;")) +
    h3("Combining the modulus with transformations") +
    p("Questions often apply a Paper 1 transformation, for example y = 2|x + 1| − 4. The inside is still linear, so the graph is still a V. Find the vertex first, then the intercepts.") +
    fig("fig1-3-transform.png", 3, "y = |x + 1| is stretched by factor 2 parallel to the y-axis, then translated 4 units down. The vertex moves from (−1, 0) to (−1, −4).",
        "Three V-shaped graphs: y = |x + 1| (grey dashed), y = 2|x + 1| (orange dashed) and y = 2|x + 1| - 4 (blue). The blue graph has vertex (-1, -4), x-intercepts (-3, 0) and (1, 0), and y-intercept (0, -2).") +
    worked(3, p("Sketch y = 2|x + 1| − 4, giving the coordinates of the vertex and of the points where the graph meets the axes."),
           p("<strong>Vertex:</strong> |x + 1| is smallest (zero) at x = −1, where y = −4. Vertex <strong>(−1, −4)</strong>.") +
           p("<strong>x-intercepts:</strong> 2|x + 1| = 4, so |x + 1| = 2, giving x + 1 = 2 or x + 1 = −2: <strong>(1, 0) and (−3, 0)</strong>.") +
           p("<strong>y-intercept:</strong> x = 0 gives y = 2(1) − 4 = −2: <strong>(0, −2)</strong>.") +
           p("Check: the arms have gradients ±2, and from (−1, −4) a rise of 4 needs a run of 2, giving x = 1 and x = −3.", "color:#4A5568;")) +
    note("Outside the Paper 2 syllabus", "Graphs of y = |f(x)| and y = f(|x|) for <strong>non-linear</strong> f are not included. Every modulus graph in Paper 2 has a linear expression inside the bars, so every one is a V shape."))

s3 = card(h2("3. Using the Graph to Count Solutions") +
    p("The solutions of f(x) = g(x) are the x-coordinates of the points where y = f(x) and y = g(x) meet. A quick sketch tells you <strong>how many</strong> solutions to expect before you do any algebra.") +
    fig("fig1-4-horizontal-lines.png", 4, "A horizontal line y = k meets y = |2x − 3| twice if k &gt; 0, once if k = 0 (at the vertex), and never if k &lt; 0.",
        "The V-shaped graph y = |2x - 3| with three horizontal dashed lines: y = 2 meets it at two points, y = 0 touches the vertex, and y = -1 lies below it.") +
    fig("fig1-5-sloping-lines.png", 5, "A sloping line can meet the V twice, once or not at all. Compare the line with the vertex, and its gradient with the arm gradients ±2.",
        "The V-shaped graph y = |2x - 3| with three dashed lines. y = x/3 + 1 meets it at two points, y = 3x - 2 meets it once at (1, 1), and y = x - 3 lies below it everywhere.") +
    table(["If the equation is", "sketch", "and count"], [
        ["|ax + b| = k", "the V and the horizontal line y = k", "2 if k &gt; 0, 1 if k = 0, none if k &lt; 0"],
        ["|ax + b| = mx + c", "the V and the sloping line", "compare the line with the vertex, and m with the arm gradients ±|a|"],
        ["|ax + b| = |cx + d|", "two Vs", "usually 2 intersections (Lesson 2)"]]) +
    worked(4, p("(a) Sketch y = |2x − 3| and y = x/3 + 1 on the same axes. Hence state the number of solutions of |2x − 3| = x/3 + 1, and find them.") +
              p("(b) Find the number of solutions of |2x − 3| = 3x − 2, giving a reason."),
           p("(a) At the vertex x = 1.5 the line is at height 1.5, above the vertex, and its gradient 1/3 lies between −2 and 2. So it crosses <strong>both arms: 2 solutions</strong> (Figure 1.5).") +
           p("Right arm (x ≥ 1.5): 2x − 3 = x/3 + 1 gives 6x − 9 = x + 3, so x = 12/5 = 2.4, which is ≥ 1.5.") +
           p("Left arm (x &lt; 1.5): 3 − 2x = x/3 + 1 gives 9 − 6x = x + 3, so x = 6/7, which is &lt; 1.5.") +
           p("<strong>x = 6/7 or x = 2.4</strong>. Check: x = 2.4 gives |1.8| = 1.8 and 0.8 + 1 = 1.8.", "") +
           p("(b) The line passes above the vertex (height 2.5 at x = 1.5), but its gradient 3 is steeper than the right arm, so it never meets the right arm. Left arm: 3 − 2x = 3x − 2 gives x = 1, which is &lt; 1.5. Right arm: 2x − 3 = 3x − 2 gives x = −1, which is not ≥ 1.5, so it is rejected. <strong>Exactly one solution, x = 1.</strong>")) +
    note("Take care", "A value found from one arm must lie on that arm. A value on the wrong side of the vertex is rejected. When asked for the number of solutions, give a reason from your sketch, such as &ldquo;the line meets the graph at two points&rdquo;."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The graph of y = |2x − 3| has its vertex at x = 3.&rdquo;",
     "The vertex is where the <strong>inside is zero</strong>: 2x − 3 = 0, so x = 3/2. For y = |ax + b| the vertex is at x = −b/a."),
    ("&ldquo;To sketch y = |2x − 3|, reflect the whole line in the x-axis.&rdquo;",
     "Only the part <strong>below</strong> the x-axis (here x &lt; 1.5) is reflected. The part above is unchanged, so the graph never goes below y = 0.")])

apps = applications([
    ("Packing tolerances", "A bag labelled 1 kg with mass m kg has error |m − 1|. A factory accepting errors of at most 0.015 kg accepts 0.985 ≤ m ≤ 1.015. The graph of error against m is a V with its vertex at m = 1."),
    ("Temperature control", "An incubator set to 37 °C reads T °C. Its controller acts on the deviation |T − 37|: readings of 35 °C and 39 °C are equally far out, 2 degrees each."),
    ("Forecast error", "A forecast of 12 mm of rain against an actual fall of r mm has absolute error |r − 12|. Weather services average such absolute errors to compare forecasts, whether they were too high or too low."),
    ("Distance on a straight road", "With a junction at position 0 km and east positive, a car at x km is |x| km from the junction. Cars at 3 km and −5 km are |3 − (−5)| = 8 km apart.")])

summ = summary([
    "<strong>|x| = x for x ≥ 0 and |x| = −x for x &lt; 0</strong>, so |x| is never negative.",
    "|x| is the distance of x from 0; |a − b| is the distance between a and b.",
    "|ab| = |a||b| and |a/b| = |a|/|b|, but |a + b| ≤ |a| + |b| in general.",
    "To remove a modulus sign, split at the value where the inside is zero.",
    "y = |ax + b| is y = ax + b with the part below the x-axis <strong>reflected in the x-axis</strong>: a V with vertex (−b/a, 0) and y-intercept (0, |b|).",
    "Transformed graphs such as y = a|x + c| + d keep the V shape, with vertex (−c, d).",
    "The number of solutions of an equation equals the number of intersections of the two graphs. A value from one arm must lie on that arm."])

prac = practice([
    (p("Evaluate |−7|, |3 − 8| and |π − 4|, giving the last in exact form."),
     "7, &nbsp;5, &nbsp;4 − π"),
    (p("Sketch y = |3x + 6|, stating the coordinates of the points where it meets the axes. Find the values of x for which y = 9."),
     "Vertex (−2, 0), y-intercept (0, 6). &nbsp;x = 1 or x = −5."),
    (p("The graph of y = |5 − 2x| is a V shape. State the coordinates of its vertex and its y-intercept, and the gradient of each arm with the interval of x on which it applies."),
     "Vertex (2.5, 0), y-intercept (0, 5). Gradient −2 for x &lt; 2.5 and +2 for x &gt; 2.5."),
    (p("Sketch y = |x − 4| and y = x/2 on the same axes. Hence state the number of solutions of |x − 4| = x/2, and find them."),
     "2 solutions: x = 8/3 and x = 8."),
    (p("Determine the set of values of the constant c for which the equation |2x + 3| = 2x + c has exactly one solution."),
     "c &gt; 3")])

book = bookrefs([dict(section="Chapter 1 Algebra: &ldquo;The modulus function&rdquo;", pages="17&ndash;18",
    examples="Example 1.13 (page 18)", keypoints="Chapter 1 Key Points 5&ndash;6 (page 22)",
    exercise="Exercise 1C, questions 1 and 4 (pages 21&ndash;22)")])
res = resources(book, "2.1", "23")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 2: Modulus Equations and Inequalities",
                     "You will use |a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup> and |x − a| &lt; b ⇔ a − b &lt; x &lt; a + b to solve equations and inequalities, and learn when a root must be rejected.")]
HTML = lesson(N, "The Modulus Function and its Graph", "Topic 2.1: Algebra &middot; Lesson 1", parts)
KEYTERMS = False
