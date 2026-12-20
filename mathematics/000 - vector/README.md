## Vector

Learning problem solving with vectors: 2-vector and 3-vector.

## 1. What is a vector?

A `vector` (បញ្ជីលេខ) is a list of numbers in one line.

```bash
a = [2, 3]        # 2 numbers, length 2
b = [1, 2, 3]     # 3 numbers, length 3
```

- Length 3 means 3 numbers. It does not mean 3 rows and 3 columns.
- Rows and columns belong to a `matrix` (តារាងលេខ), which is lesson 2.

## 2. Dot product

`dot product` (ផលគុណចុច) turns two vectors into one number.

1. Multiply the numbers at the same position.
2. Add all the results.

```bash
a = [2, 3]
b = [4, 5]

a . b = 2*4 + 3*5 = 8 + 15 = 23
```

Rules:
- Both vectors must have the same length.
- The result is one number, not a vector.
- The result can be positive, zero or negative.

```bash
a = [-2, 5]
b = [3, -1]

(-2)*3 + 5*(-1) = -6 + (-5) = -11     # negative is fine
```

Sign rules for the multiply step:

```bash
(+) x (+) = (+)
(-) x (+) = (-)
(+) x (-) = (-)
(-) x (-) = (+)
```

## 3. What the sign of the result means

```bash
a . b > 0     # similar direction
a . b = 0     # perpendicular (no relation)
a . b < 0     # opposite direction
```

A vector dotted with itself is never negative: `a . a >= 0`.

## 4. Why vectors matter in AI Engineering

The AI only knows numbers. So we convert everything into a `vector` first:

```bash
"cat"           ->  [0.2, -0.5, 0.9, ...]    (word)
រូបភាព 1 ភីកសែល   ->  [255, 128, 0]            (red, green, blue)
ផ្ទះ              ->  [120, 3, 2]               (size m2, bedrooms, bathrooms)
```

The vector is the language of AI.

A neuron is a dot product of `input` (ទិន្នន័យចូល) and `weight` (ទម្ងន់):

```bash
input  x  = [ទំហំផ្ទះ, បន្ទប់គេង, បន្ទប់ទឹក]
weight w  = [ 50 ,   200 ,   100 ]

output    = x . w = ទំហំ*50 + បន្ទប់គេង*200 + បន្ទប់ទឹក*100
```

- A positive weight helps the output go up.
- A negative weight pushes the output down (example: distance from the city).
- A big model like ChatGPT or Claude does billions of these dot products for one answer.

Dot product is also used to measure how similar two vectors are:
- search by meaning
- recommendation (YouTube, TikTok)
- RAG and embedding

## 5. Where vector leads

```bash
vector  ->  matrix  ->  gradient  ->  neural network
  |           |            |               |
dot       many dot     direction      many neurons
product   products     of learning    working together
```

## 6. Files in this folder

- `three_vector_002.py`: multiply 3 vectors position by position, then add.
  Example: a=[2,3,5], b=[5,3,7], c=[1,2,3] gives 2*5*1 + 3*3*2 + 5*7*3 = 133.
  Note: this is practice for loops. The real dot product uses only 2 vectors.

## Common mistakes

- Write `a[position]`, not `position[a]`.
- Check 3 lengths with `or`: `len(a) != len(b) or len(b) != len(c)`.
- Multiply first, then add.
- Keep the minus sign when a number is negative.
