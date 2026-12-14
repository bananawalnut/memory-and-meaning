# Four experiments with memory

Open `reader/index.html` in a browser after downloading the repository to use the controls. All four examples use synthetic data. Reload the page to restore the starting values.

## Which way is “bank”?

Change the sentence. The coloured diamond is the cue, and each percentage shows how much weight the cue gives a stored vector. Then turn system B while keeping the sentence fixed. Which change affects the weights?

<!-- figure: meaning-and-rotation -->

A rotation applied to every vector, including the cue, preserves their dot products. The model applies softmax to 2.5 times those dot products, so it returns the same weights. The retrieved vector rotates along with its coordinate system. Here we specified which word corresponds to which point. Lab 03 asks how to learn that correspondence.

## Which points determine the convex hull?

Drag the hollow point or select it and use the arrow keys. Move it around inside the shaded region, then across an edge. Any point can move. Predict when the shaded region will change.

<!-- figure: convex-hull -->

The convex hull contains every weighted average of these six points with nonnegative weights that sum to one. Interior points can change a particular average without changing the set of possible averages. In a memory model, the update rule determines which averages are actually reachable. See W56 and Lab 07.

## When do three memories leave a hole?

Each position in the left triangle assigns weights to A, B and C that total 100%. Each shaded region marks the mixtures in which one memory reaches the chosen minimum. On the right, the **nerve** records intersections. An edge means two regions intersect. A filled face means all three intersect.

<!-- figure: memory-overlaps -->

Compare 30%, 45% and 55%. At 45%, two weights can meet the cutoff, but three would require at least 135%. The three edges enclose a hole. Above 50% even a pair is impossible. This example shows how thresholding alone can produce a topological feature. See W78 and Lab 09.

## Can every pair agree?

Click a spin to flip its sign. A dashed line marks a preference that the pair violates. First try to satisfy all three edges with all patterns enabled. Then switch to one pattern and try again.

<!-- figure: spin-frustration -->

The three stored patterns are (−1, +1, +1), (+1, −1, +1) and (+1, +1, −1). For each pair we sum the products of its two signs across the selected patterns and divide by three. With all three patterns every pair prefers opposite signs. Once A and B differ and B and C differ, A and C must agree. This conflict is called *frustration*. One frustrated triangle alone cannot establish a spin-glass phase. See W54–W55 and Lab 06.
