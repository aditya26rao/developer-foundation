# CSS – Introduction, CSS Types and Selectors

## 1. What is CSS?

**CSS stands for Cascading Style Sheets.**

CSS is a stylesheet language used to style and design HTML webpages.

HTML defines the structure of a webpage, whereas CSS controls its appearance.

### What can we do with CSS?

- Change text colors and background colors.
- Change font sizes and font styles.
- Add borders and shadows.
- Control width and height.
- Add spacing using margin and padding.
- Create layouts using Flexbox and Grid.
- Make webpages responsive for different screen sizes.

**Example:**

HTML:

```html
<h1>Hello World</h1>
```

CSS:

```css
h1 {
    color: blue;
}
```

The heading will appear in blue.

---

## 2. Three Ways to Apply CSS

There are three main ways to apply CSS to HTML.

1. Inline CSS
2. Internal CSS
3. External CSS

### A. Inline CSS

Inline CSS is written directly inside an HTML element using the `style` attribute.

**Syntax:**

```html
<tag style="property: value;">Content</tag>
```

**Example:**

```html
<h1 style="color: orangered;">
    Welcome to CSS
</h1>
```

**Explanation:**

- `style` is an HTML attribute.
- `color` is the CSS property.
- `orangered` is the property value.

**Important points:**

- Inline CSS applies styles directly to an individual element.
- It is useful for quick testing or exceptional one-off styles.
- It is generally not recommended for maintaining large projects.

### B. Internal CSS

Internal CSS is written inside the `<style>` element, usually within the `<head>` section of an HTML document.

**Syntax:**

```html
<head>
    <style>
        selector {
            property: value;
        }
    </style>
</head>
```

**Example:**

```html
<head>
    <style>
        h1 {
            color: green;
        }

        p {
            font-size: 18px;
        }
    </style>
</head>
```

**Important points:**

- Internal CSS is written within the HTML file.
- It can style multiple elements on the same page.
- It is suitable for single-page examples and practice.

### C. External CSS

External CSS is written in a separate file with the `.css` extension.

It is connected to an HTML document using the `<link>` element.

**Project structure:**

```text
css-learning/
│
├── index.html
└── style.css
```

**HTML – index.html**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>External CSS</title>

    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Learning External CSS</h1>
    <p>This is my first external CSS example.</p>
</body>
</html>
```

**CSS – style.css**

```css
h1 {
    color: blue;
}

p {
    color: green;
    font-size: 18px;
}
```

**Explanation:**

```html
<link rel="stylesheet" href="style.css">
```

| Attribute | Purpose |
| --- | --- |
| `link` | Connects an external resource |
| `rel` | Defines the relationship with the document |
| `stylesheet` | Specifies that the linked file is a stylesheet |
| `href` | Specifies the location of the CSS file |

**Important points:**

- External CSS keeps HTML and CSS separate.
- The same CSS file can be reused across multiple HTML pages.
- It is commonly preferred in real-world projects.
- The file path in `href` must be correct.

---

## 3. CSS Syntax

A CSS rule consists of a selector and a declaration block.

**Syntax:**

```css
selector {
    property: value;
}
```

**Example:**

```css
h1 {
    color: red;
    font-size: 30px;
    text-align: center;
}
```

### Understanding CSS syntax

| Component | Meaning |
| --- | --- |
| `h1` | Selector |
| `{ }` | Declaration block |
| `color` | CSS property |
| `red` | Property value |
| `font-size` | CSS property |
| `30px` | Property value |
| `;` | Ends a declaration |

A property and its value together form a **declaration**.

Example:

```css
color: red;
```

Here:

- Property = `color`
- Value = `red`

---

## 4. CSS Selectors

CSS selectors identify the HTML elements that should receive styles.

### A. Element Selector

An element selector selects all HTML elements with the specified tag name.

**Syntax:**

```css
element-name {
    property: value;
}
```

**Example:**

```css
p {
    color: green;
}
```

This applies green text color to all paragraph elements.

HTML:

```html
<p>First paragraph</p>
<p>Second paragraph</p>
<p>Third paragraph</p>
```

All three paragraphs will have green text.

### B. Class Selector

A class selector targets HTML elements using their `class` attribute.

In CSS, a class selector starts with a dot (`.`).

**Syntax:**

```css
.classname {
    property: value;
}
```

**HTML:**

```html
<p class="brown">First paragraph</p>
<p class="brown">Second paragraph</p>
```

**CSS:**

```css
.brown {
    color: brown;
}
```

Both paragraphs will have brown text.

**Important points:**

- A class can be reused on multiple elements.
- Multiple elements can share the same class.
- An HTML element can have multiple classes.

Example:

```html
<p class="brown highlight">
    Learning CSS classes
</p>
```

### C. ID Selector

An ID selector targets an HTML element using its `id` attribute.

In CSS, an ID selector starts with a hash (`#`).

**Syntax:**

```css
#idname {
    property: value;
}
```

**HTML:**

```html
<p id="blue">This paragraph is blue.</p>
```

**CSS:**

```css
#blue {
    color: blue;
}
```

**Important points:**

- An ID should be unique within an HTML document.
- An ID selector starts with `#`.
- IDs are commonly used to identify individual elements.

### D. Grouping Selector

A grouping selector allows you to apply the same CSS styles to multiple selectors.

Separate selectors using commas.

**Syntax:**

```css
selector1, selector2 {
    property: value;
}
```

**Example:**

```css
h2, p {
    color: green;
}
```

This applies green text color to all `<h2>` and `<p>` elements.

Instead of writing:

```css
h2 {
    color: green;
}

p {
    color: green;
}
```

You can write:

```css
h2, p {
    color: green;
}
```

This reduces repeated CSS code.

---

## 5. Difference Between Class and ID

| Feature | Class | ID |
| --- | --- | --- |
| CSS symbol | `.` | `#` |
| HTML attribute | `class` | `id` |
| Reusability | Can be reused | Should be unique |
| Usage | Styling multiple elements | Identifying an individual element |
| Example | `.brown` | `#blue` |

Example:

```html
<p class="brown">Paragraph one</p>
<p class="brown">Paragraph two</p>

<p id="blue">Paragraph three</p>
```

```css
.brown {
    color: brown;
}

#blue {
    color: blue;
}
```

---

## 6. CSS Comments

Comments are used to explain or organize CSS code.

Browsers ignore comments when applying styles.

**Syntax:**

```css
/* This is a CSS comment */

h1 {
    color: red;
}
```

You can also use comments to organize your stylesheet:

```css
/* Heading styles */
h1 {
    color: blue;
}

/* Paragraph styles */
p {
    font-size: 18px;
}
```

---

## 7. CSS Cascade

The word **Cascading** in CSS refers to how the browser decides which CSS declarations apply when multiple rules affect the same element.

The browser considers several factors:

1. Origin and importance of the CSS declaration.
2. Cascade layer priority.
3. Selector specificity.
4. Source order.

For the basic examples in this lesson, remember that when two normal declarations have equal specificity, the declaration appearing later wins.

### Example

HTML:

```html
<p>This is a paragraph.</p>
```

Internal CSS:

```css
p {
    color: green;
}
```

External CSS:

```css
p {
    color: purple;
}
```

If the external stylesheet is loaded after the internal CSS, the paragraph will be purple because both selectors have equal specificity.

### Important

The order in which CSS files and style blocks are loaded can affect the final result.

However, later source order does not automatically override a selector with higher specificity.

---

## 8. CSS Specificity

Specificity is the priority assigned to a selector when multiple CSS rules target the same element and property.

For the basic selectors covered in this lesson, the specificity is:

| Selector | Specificity |
| --- | --- |
| Element selector `p` | `0-0-1` |
| Class selector `.brown` | `0-1-0` |
| ID selector `#blue` | `1-0-0` |
| Inline style | Higher than normal selector specificity |

### Example

HTML:

```html
<p id="blue" class="brown">
    Learning CSS specificity
</p>
```

CSS:

```css
p {
    color: green;
}

.brown {
    color: brown;
}

#blue {
    color: blue;
}
```

**Result:** The text will be blue because the ID selector has greater specificity than the class and element selectors.

Now add inline CSS:

```html
<p id="blue" class="brown" style="color: orange;">
    Learning CSS specificity
</p>
```

**Result:** The text will be orange because the inline style takes precedence over these normal stylesheet declarations.

Note: `!important`, cascade layers, inheritance, and other cascade rules can change the result. Learn those in more detail later.

---

## 9. Common CSS Properties

| Property | Purpose | Example |
| --- | --- | --- |
| `color` | Changes text color | `color: red;` |
| `background-color` | Changes background color | `background-color: yellow;` |
| `font-size` | Changes text size | `font-size: 20px;` |
| `font-family` | Changes font | `font-family: Arial;` |
| `font-weight` | Changes text thickness | `font-weight: bold;` |
| `text-align` | Aligns text | `text-align: center;` |
| `width` | Sets element width | `width: 300px;` |
| `height` | Sets element height | `height: 200px;` |
| `border` | Adds a border | `border: 1px solid black;` |
| `margin` | Adds outside spacing | `margin: 20px;` |
| `padding` | Adds inside spacing | `padding: 20px;` |

---

## 10. Quick Revision

| Topic | Remember |
| --- | --- |
| CSS | Cascading Style Sheets |
| Inline CSS | Written inside the HTML `style` attribute |
| Internal CSS | Written inside `<style>` |
| External CSS | Written in a separate `.css` file |
| Element selector | `p { }` |
| Class selector | `.classname { }` |
| ID selector | `#idname { }` |
| Grouping selector | `h1, p { }` |
| CSS comments | `/* comment */` |
| CSS cascade | Determines which declarations apply |
| Specificity | Helps resolve competing CSS declarations |
| External stylesheet | Connected using `<link>` |

### Key points to remember

- HTML provides structure; CSS provides presentation.
- A CSS rule contains a selector and declarations.
- Classes can be reused across multiple elements.
- IDs should be unique within a document.
- External CSS is commonly used in professional projects.
- When specificity is equal, later applicable declarations generally win.
- Inline styles override normal stylesheet declarations for the same property.

---

DOM 

![alt text](image-1.png)


# **CSS Selectors (12 Types)**

1. **Universal Selector** – `*`
2. **Element Selector** – `p`
3. **Class Selector** – `.class`
4. **ID Selector** – `#id`
5. **Grouping Selector** – `h1, p`
6. **Descendant Selector** – `div p`
7. **Child Selector** – `div > p`
8. **Adjacent Sibling Selector** – `div + p`
9. **General Sibling Selector** – `div ~ p`
10. **Attribute Selector** – `[type="text"]`
11. **Pseudo-class Selector** – `:hover`
12. **Pseudo-element Selector** – `::before`

# **Box Model –&#x20;**`box-sizing`**&#x20;(2 Values)**

1\. `content-box`**&#x20;(Default):** The specified width and height apply only to the content. Padding and border are added to the total size.

2\. `border-box`**:** The specified width and height include content, padding, and border.

**Note:** Margin is excluded in both values.


# ::after and ::before
- ::before – Inserts generated content before an element's content.
- ::after – Inserts generated content after an element's content.

```css
h1::before {
    content: "★ ";
}

h1::after {
    content: " ★";
}

```

# Flexbox
- Main axis: Default direction is left to right (row).
- Cross axis: Perpendicular to the main axis (top to bottom).

```css
flex-direction   Main axis      Cross axis
row (default)    Left → Right   Top → Bottom
row-reverse      Right → Left   Top → Bottom
column           Top → Bottom   Left → Right
column-reverse    Bottom → Top  Left → Right
```