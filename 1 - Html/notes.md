
# HTML – HyperText Markup Language

## 1. What is HTML?

**HTML (HyperText Markup Language)** is the standard markup language used to create and structure web pages.

- HTML defines the structure of a webpage.
- It tells the browser how to display content.
- It uses elements (tags) to organize content such as headings, paragraphs, images, links, and tables.

**Example:** HTML provides the structure of a webpage, CSS handles its styling, and JavaScript adds functionality.

![alt text](image.png)

## 2. Basic Structure of an HTML Document

Every HTML document follows a standard structure.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>First HTML Page</title>
</head>
<body>
    <h1>Welcome to HTML</h1>
    <p>This is my first HTML page.</p>
</body>
</html>
```

### Explanation of HTML Structure

| Element | Description |
|---|---|
| `<!DOCTYPE html>` | Declares that the document uses HTML5. |
| `<html>` | Root element of an HTML document. |
| `<head>` | Contains metadata and page information. |
| `<meta>` | Provides metadata about the webpage. |
| `<title>` | Defines the title displayed in the browser tab. |
| `<body>` | Contains the actual visible content of the webpage. |

## 3. Understanding the Head and Body

An HTML document mainly contains two important sections:

### A. Head Section (`<head>`)

The `<head>` element contains metadata and information about the webpage.

Metadata is information about the webpage that is generally not displayed as page content.

**Common elements inside the head:**

- `<title>` – Sets the browser tab title.
- `<meta charset="UTF-8">` – Defines character encoding.
- `<meta name="viewport">` – Helps make the webpage responsive on different screen sizes.
- `<link>` – Connects external resources such as CSS files.
- `<script>` – Can connect JavaScript files.

### B. Body Section (`<body>`)

The `<body>` element contains the actual content displayed on the webpage.

Examples:

- Headings
- Paragraphs
- Images
- Links
- Lists
- Tables
- Forms

**Remember:**
- Head = Metadata and page information.
- Body = Actual webpage content.

## 4. HTML Heading Tags

HTML provides six levels of heading tags, from `<h1>` to `<h6>`.

| Tag | Description |
|---|---|
| `<h1>` | Main heading (highest importance) |
| `<h2>` | Second-level heading |
| `<h3>` | Third-level heading |
| `<h4>` | Fourth-level heading |
| `<h5>` | Fifth-level heading |
| `<h6>` | Sixth-level heading (lowest importance) |

### Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>HTML Headings</title>
</head>
<body>

    <h1>Heading H1</h1>
    <h2>Heading H2</h2>
    <h3>Heading H3</h3>
    <h4>Heading H4</h4>
    <h5>Heading H5</h5>
    <h6>Heading H6</h6>

</body>
</html>
```

### Important Points

1. HTML provides six heading levels.
2. `<h1>` represents the most important heading.
3. `<h6>` represents the least important heading.
4. Headings help organize webpage content.
5. Use headings according to their meaning and document hierarchy, not just their visual size.

## 5. Important HTML Terminology

| Term | Meaning |
|---|---|
| HTML | HyperText Markup Language |
| Tag | Markup written inside angle brackets, such as `<h1>`. |
| Element | Complete HTML structure, including opening tag, content, and closing tag when applicable. |
| Attribute | Provides additional information about an HTML element. |
| Metadata | Information about a webpage. |
| HTML5 | The modern major version of HTML. |




# HTML – Elements, Attributes, Links, Images and Lists

## 1. HTML Attributes

Attributes provide additional information about HTML elements.

They are written inside the opening tag.

### Syntax

```html
<tagname attribute="value">Content</tagname>
```

### Example

```html
<h1 title="Its the Tooltip">
    Lorem ipsum dolor sit amet.
</h1>
```

**Explanation:**
- `h1` – HTML heading element.
- `title` – Attribute.
- `"Its the Tooltip"` – Attribute value.

**Important:** When you move your mouse over the heading, the browser displays the title as a tooltip.

### Common HTML Attributes

| Attribute | Description |
|---|---|
| `title` | Provides additional information, usually shown as a tooltip. |
| `id` | Defines a unique identifier for an element. |
| `class` | Assigns a class to one or more elements. |
| `style` | Adds inline CSS styling. |
| `href` | Specifies the destination of a link. |
| `src` | Specifies the source of an image or other resource. |
| `alt` | Provides alternative text for an image. |
| `width` | Specifies the width of an element. |

---

## 2. HTML Anchor Tag (`<a>`)

The anchor tag is used to create hyperlinks.

It allows users to navigate to:
- External websites.
- Other HTML pages.
- Email addresses.
- Phone numbers.
- Specific sections of a webpage.

### Syntax

```html
<a href="URL">Link Text</a>
```

The `href` attribute specifies where the link should navigate.

### Types of Links

**1. External Website Link**

Used to navigate to another website.

```html
<a href="https://chaicode.com">Click Here</a>
```

**2. Email Link**

Opens the user's default email application.

```html
<a href="mailto:aditya@gmail.com">Email</a>
```

**3. Internal Page Link**

Used to navigate to another HTML page within your project.

```html
<a href="./first-page.html">Click Here Web Page</a>
```

**4. Phone Link**

Allows users to initiate a phone call on supported devices.

```html
<a href="tel:+916305393066">Phone</a>
```

### Quick Revision

| Link Type | Syntax |
|---|---|
| Website | `href="https://example.com"` |
| Email | `href="mailto:abc@gmail.com"` |
| Phone | `href="tel:+911234567890"` |
| Internal Page | `href="./page.html"` |

---

## 3. HTML Image Tag (`<img>`)

The `<img>` tag is used to display images on a webpage.

It is a **void element**, which means it does not require a closing tag.

### Syntax

```html
<img src="image.png" alt="Description" />
```

### Example

```html
<img src="./image.png" width="300" alt="Sample Image" />
```

### Explanation

| Attribute | Description |
|---|---|
| `src` | Specifies the image location or path. |
| `alt` | Provides alternative text if the image cannot load and supports accessibility. |
| `width` | Specifies the image width. |
| `height` | Specifies the image height. |

### Understanding Image Paths

**Relative Path:**

```html
<img src="./image.png" alt="Sample Image" />
```

- `./` refers to the current directory.
- `image.png` is the image filename.

**Absolute URL:**

```html
<img src="https://example.com/image.png" alt="Example Image" />
```

This loads an image from an external URL.

**Important:** Always provide meaningful `alt` text when an image conveys information. Use `alt=""` for purely decorative images.

---

## 4. HTML Block-Level Elements

Block-level elements generally start on a new line and occupy the available width of their parent container.

### Examples

- `<h1>` to `<h6>`
- `<p>`
- `<div>`
- `<ul>`
- `<ol>`
- `<li>`

### Example

```html
<h1>Block Elements</h1>

<p>This is a paragraph.</p>

<div>
    This is a div element.
</div>

<ul>
    <li>HTML</li>
    <li>CSS</li>
    <li>JavaScript</li>
</ul>
```

**Key Points:**
- Generally start on a new line.
- Usually occupy the available width.
- Can contain other elements, subject to HTML nesting rules.

---

## 5. HTML Inline Elements

Inline elements do not normally start on a new line. They occupy only the space required by their content.

### Examples

- `<a>`
- `<img>`
- `<span>`
- `<strong>`
- `<em>`
- `<i>`

### Example

```html
<p>
    Learn <strong>HTML</strong> and
    <em>Web Development</em>.
</p>
```

### Block vs Inline Elements

| Block Elements | Inline Elements |
|---|---|
| Start on a new line by default. | Stay within the current line. |
| Usually occupy available width. | Occupy the required content width. |
| Can contain inline elements. | Generally contain text and other phrasing content. |
| Example: `<div>`, `<p>`, `<h1>` | Example: `<span>`, `<a>`, `<strong>` |

**Note:** CSS can change an element's display behavior using properties such as `display: block`, `display: inline`, and `display: inline-block`.

Also, `<img>` is an inline-level replaced element by default, but its behavior differs from ordinary text-based inline elements.

---

## 6. HTML Text Formatting Elements

HTML provides different elements to format and emphasize text.

### A. Strong Tag (`<strong>`)

Used to indicate that text has strong importance.

```html
<p>Lorem ipsum <strong>dolor</strong> sit amet.</p>
```

Browsers generally display strong text in bold.

### B. Italic Tag (`<i>`)

Used to represent text in an alternate voice or mood, or for terms such as technical terms.

```html
<p>Lorem ipsum <i>dolor</i> sit amet.</p>
```

Browsers generally display this text in italics.

### C. Emphasis Tag (`<em>`)

Used to emphasize text.

```html
<p>Lorem ipsum <em>dolor</em> sit amet.</p>
```

Browsers generally display emphasized text in italics.

### Difference Between Formatting Tags

| Tag | Purpose | Default Appearance |
|---|---|---|
| `<strong>` | Strong importance | Bold |
| `<b>` | Draw attention without adding importance | Bold |
| `<i>` | Alternate voice or mood | Italic |
| `<em>` | Emphasis | Italic |

**Important:** `<strong>` and `<em>` carry semantic meaning, whereas `<b>` and `<i>` do not convey the same importance or emphasis.

---

## 7. HTML Division Tag (`<div>`)

The `<div>` tag is a block-level container used to group HTML elements.

It is commonly used to organize webpage sections and apply CSS styling.

### Example

```html
<div>
    <h1>Block Elements</h1>

    <ul>
        <li>Heading h1 to h6</li>
        <li>ol, ul</li>
        <li>li</li>
        <li>p</li>
    </ul>
</div>

<div>
    <h1>Inline Elements</h1>

    <ul>
        <li>a tags</li>
        <li>img</li>
        <li>em</li>
    </ul>
</div>
```

**Key Points:**
- `<div>` groups related elements.
- It is a block-level element by default.
- It does not provide any special semantic meaning.
- It is frequently used with CSS classes and IDs.

---

## 8. HTML Lists

HTML provides three main types of lists.

1. Unordered List (`<ul>`)
2. Ordered List (`<ol>`)
3. Description List (`<dl>`)

### A. Unordered List (`<ul>`)

Used when the order of items does not matter.

By default, browsers display bullet points.

**Example:**

```html
<ul>
    <li>Orange Tea</li>
    <li>Black Tea</li>
    <li>Ginger Tea</li>
</ul>
```

**Output:**
- Orange Tea
- Black Tea
- Ginger Tea

### B. Ordered List (`<ol>`)

Used when the order of items matters.

By default, browsers display numbered items.

**Example:**

```html
<ol>
    <li>Orange Tea</li>
    <li>Black Tea</li>
    <li>Ginger Tea</li>
</ol>
```

**Output:**
1. Orange Tea
2. Black Tea
3. Ginger Tea

### C. Description List (`<dl>`)

Used to display terms along with their descriptions.

**Example:**

```html
<dl>
    <dt>HTML</dt>
    <dd>Used to structure web pages.</dd>

    <dt>CSS</dt>
    <dd>Used to style web pages.</dd>

    <dt>JavaScript</dt>
    <dd>Used to add interactivity.</dd>
</dl>
```

### List Elements Explained

| Tag | Description |
|---|---|
| `<ul>` | Creates an unordered list. |
| `<ol>` | Creates an ordered list. |
| `<li>` | Defines a list item. |
| `<dl>` | Creates a description list. |
| `<dt>` | Defines a term. |
| `<dd>` | Defines a description. |

---

## 9. Complete HTML Example

The following example combines the concepts covered in this lesson.

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML Elements Practice</title>
</head>

<body>

    <!-- Headings -->
    <h1 title="Main Heading">Welcome to HTML</h1>
    <h2>HTML Learning</h2>

    <!-- Links -->
    <a href="https://chaicode.com">Visit Website</a>
    <a href="mailto:aditya@gmail.com">Send Email</a>
    <a href="./first-page.html">Visit My Page</a>
    <a href="tel:+919966313852">Call Me</a>

    <!-- Image -->
    <img src="./image.png" width="300" alt="Sample Image">

    <!-- Text Formatting -->
    <p>Learn <strong>HTML</strong> and <em>Web Development</em>.</p>

    <!-- Block Elements -->
    <div>
        <h2>Block Elements</h2>
        <ul>
            <li>Heading</li>
            <li>Paragraph</li>
            <li>Division</li>
        </ul>
    </div>

    <!-- Inline Elements -->
    <div>
        <h2>Inline Elements</h2>
        <ul>
            <li>Anchor</li>
            <li>Image</li>
            <li>Strong</li>
            <li>Emphasis</li>
        </ul>
    </div>

    <!-- Ordered List -->
    <h2>My Learning Order</h2>
    <ol>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
    </ol>

</body>
</html>
```

---

## 10. Quick Revision

| Concept | HTML Tag |
|---|---|
| Heading | `<h1>` to `<h6>` |
| Paragraph | `<p>` |
| Hyperlink | `<a>` |
| Image | `<img>` |
| Division | `<div>` |
| Unordered List | `<ul>` |
| Ordered List | `<ol>` |
| List Item | `<li>` |
| Strong Importance | `<strong>` |
| Emphasis | `<em>` |
| Italic | `<i>` |
| Bold | `<b>` |




# HTML – Tables and Forms

# 1. HTML Tables

## What is an HTML Table?

An HTML table is used to organize and display data in rows and columns.

Tables are useful for displaying structured information such as:

- Employee details
- Student records
- Product information
- Attendance records
- Reports

## 2. Basic Structure of an HTML Table

HTML provides different tags to create and organize tables.

| Tag | Description |
|---|---|
| `<table>` | Defines an HTML table. |
| `<thead>` | Groups the table header content. |
| `<tbody>` | Groups the main table content. |
| `<tfoot>` | Groups the table footer content. |
| `<tr>` | Defines a table row. |
| `<th>` | Defines a header cell. |
| `<td>` | Defines a standard data cell. |
| `<caption>` | Defines a title or caption for the table. |

## 3. Basic Table Example

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML Table</title>
</head>
<body>

    <table border="1">
        <thead>
            <tr>
                <th>Name</th>
                <th>Email</th>
                <th>DOB</th>
            </tr>
        </thead>

        <tbody>
            <tr>
                <td>Aditya</td>
                <td>aditya@gmail.com</td>
                <td>26/09/2002</td>
            </tr>
        </tbody>
    </table>

</body>
</html>
```

### Explanation

**1. `<table>`**

Creates the table.

```html
<table border="1">
```

The `border` attribute is an old HTML presentation attribute. It is better to use CSS for borders in modern development.

**2. `<thead>`**

Contains the header section of the table.

**3. `<tr>`**

Creates a row in the table.

**4. `<th>`**

Creates a header cell. Browsers generally display it in bold and center-aligned.

**5. `<tbody>`**

Contains the main data of the table.

**6. `<td>`**

Creates a normal data cell.

## 4. Understanding Table Rows and Columns

Consider this example:

| Name | Email | DOB |
|---|---|---|
| Aditya | aditya@gmail.com | 26/09/2002 |
| Rahul | rahul@gmail.com | 15/05/2001 |

- Rows are horizontal.
- Columns are vertical.
- Each `<tr>` represents one row.
- Each `<th>` or `<td>` represents a cell.

## 5. Table Styling Using CSS

In modern HTML, use CSS instead of the old `border` attribute.

```html
<style>
    table {
        border-collapse: collapse;
        width: 100%;
    }

    th, td {
        border: 1px solid black;
        padding: 10px;
        text-align: left;
    }

    th {
        background-color: lightgray;
    }
</style>
```

### Important CSS Properties

| Property | Purpose |
|---|---|
| `border` | Adds a border around elements. |
| `border-collapse` | Combines adjacent table borders. |
| `padding` | Adds space inside cells. |
| `width` | Sets the table width. |
| `text-align` | Aligns text horizontally. |
| `background-color` | Sets the background color. |

---

# 6. HTML Forms

## What is an HTML Form?

An HTML form is used to collect information from users.

Forms are commonly used for:

- Login pages
- Registration pages
- Contact forms
- Search forms
- Feedback forms
- Job applications

HTML provides different input elements to collect user information.

## 7. Basic Form Structure

```html
<form>
    <label for="email">Email:</label>
    <input type="email" id="email">

    <label for="password">Password:</label>
    <input type="password" id="password">

    <button type="submit">Login</button>
    <button type="reset">Reset</button>
</form>
```

### Explanation of Form Tags

| Tag | Description |
|---|---|
| `<form>` | Creates an HTML form. |
| `<label>` | Defines a label for an input field. |
| `<input>` | Creates an input field. |
| `<textarea>` | Creates a multi-line text input. |
| `<button>` | Creates a clickable button. |
| `<select>` | Creates a dropdown list. |
| `<option>` | Defines an option inside a dropdown. |

## 8. Understanding the Form Element

The `<form>` element acts as a container for user input fields.

### Syntax

```html
<form action="/login" method="POST">

    <!-- Form elements -->

</form>
```

### Important Form Attributes

| Attribute | Description |
|---|---|
| `action` | Specifies where the form data should be submitted. |
| `method` | Specifies how the form data is sent. |
| `autocomplete` | Controls browser autocomplete behavior. |
| `target` | Specifies where the response should be displayed. |

### Form Methods

**GET Method**

- Sends form data through URL query parameters.
- Commonly used for search forms and retrieving data.
- Data may be visible in the browser URL.

```html
<form action="/search" method="GET">
    <input type="text" name="query">
    <button type="submit">Search</button>
</form>
```

**POST Method**

- Sends form data in the request body.
- Commonly used for registration and login submissions.
- Does not automatically make the data secure; use HTTPS.

```html
<form action="/login" method="POST">
    <input type="email" name="email">
    <input type="password" name="password">
    <button type="submit">Login</button>
</form>
```

---

# 9. HTML Input Types

The `<input>` element provides different types of fields depending on the information being collected.

| Input Type | Purpose |
|---|---|
| `text` | Accepts normal text. |
| `email` | Accepts an email address. |
| `password` | Accepts a password with masked characters. |
| `number` | Accepts numeric input. |
| `date` | Allows users to select a date. |
| `radio` | Allows users to select one option from a group. |
| `checkbox` | Allows users to select multiple options. |
| `file` | Allows users to upload files. |
| `tel` | Accepts telephone numbers. |
| `url` | Accepts a URL. |
| `submit` | Creates a form submission button. |
| `reset` | Resets form controls to their initial values. |

### Examples

**Text Input**

```html
<input type="text" placeholder="Enter your name">
```

**Email Input**

```html
<input type="email" placeholder="Enter your email">
```

**Password Input**

```html
<input type="password" placeholder="Enter your password">
```

**Number Input**

```html
<input type="number" placeholder="Enter your age">
```

**Date Input**

```html
<input type="date">
```

**Radio Input**

```html
<input type="radio" name="gender" value="male"> Male
<input type="radio" name="gender" value="female"> Female
```

Radio buttons with the same `name` belong to one group, allowing the user to select one option.

**Checkbox Input**

```html
<input type="checkbox" name="skills" value="html"> HTML
<input type="checkbox" name="skills" value="css"> CSS
<input type="checkbox" name="skills" value="javascript"> JavaScript
```

Checkboxes allow multiple selections.

**File Input**

```html
<input type="file">
```

---

# 10. HTML Label Element

The `<label>` element defines a description for an input field.

It improves usability and accessibility.

### Example

```html
<label for="email">Email:</label>
<input type="email" id="email">
```

### Understanding `for` and `id`

- `for` in the label should match the `id` of the input.
- Clicking the label focuses the associated input field.

**Important:** Each input should have a unique `id` within the page.

---

# 11. HTML Textarea

The `<textarea>` element is used to collect multi-line text from users.

It is useful for:

- Feedback
- Comments
- Messages
- Descriptions
- Address information

### Syntax

```html
<textarea
    name="message"
    id="message"
    rows="5"
    cols="30"
    placeholder="Enter your message">
</textarea>
```

### Important Attributes

| Attribute | Description |
|---|---|
| `name` | Identifies the field when submitting form data. |
| `id` | Provides a unique identifier. |
| `rows` | Specifies the visible number of text rows. |
| `cols` | Specifies the approximate visible width in characters. |
| `placeholder` | Displays a hint inside the textarea. |
| `maxlength` | Specifies the maximum number of characters. |
| `required` | Makes the field mandatory. |

---

# 12. HTML Button Types

HTML provides different button types.

| Button Type | Description |
|---|---|
| `submit` | Submits the form. |
| `reset` | Resets form fields. |
| `button` | Creates a general-purpose button. |

### Example

```html
<form>

    <input type="email" placeholder="Email">

    <button type="submit">Login</button>

    <button type="reset">Reset</button>

    <button type="button">Click Me</button>

</form>
```

**Important:** A `<button>` inside a form defaults to `type="submit"` if no type is specified. Always specify the intended type.

---

# 13. Required and Placeholder Attributes

HTML provides attributes to improve form usability and basic validation.

### Placeholder

Displays a hint inside the input field.

```html
<input type="text" placeholder="Enter your name">
```

### Required

Makes the input mandatory before submitting the form.

```html
<input type="email" required>
```

### Example

```html
<form>
    <label for="email">Email:</label>
    <input
        type="email"
        id="email"
        name="email"
        placeholder="Enter your email"
        required
    >

    <button type="submit">Submit</button>
</form>
```

---

# 14. Complete Login Form Example

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Form</title>
</head>

<body>

    <h1>Login Form</h1>

    <form action="/login" method="POST">

        <div>
            <label for="email">Email:</label>
            <input
                type="email"
                id="email"
                name="email"
                placeholder="Enter your email"
                required
            >
        </div>

        <div>
            <label for="password">Password:</label>
            <input
                type="password"
                id="password"
                name="password"
                placeholder="Enter your password"
                required
            >
        </div>

        <button type="submit">Login</button>
        <button type="reset">Reset</button>

    </form>

</body>
</html>
```

# HTML – Semantic Elements

## 1. What is Semantic HTML?

Semantic HTML means using HTML elements that clearly describe the meaning and purpose of their content.

In simple words, semantic elements tell the browser and developers what a particular section of a webpage represents.

For example:

- `<header>` – Represents the header section.
- `<nav>` – Represents navigation links.
- `<main>` – Represents the main content.
- `<article>` – Represents independent content.
- `<section>` – Represents a related section.
- `<footer>` – Represents the footer section.

### Why Do We Use Semantic HTML?

1. **Readability:** Makes HTML code easier to understand.
2. **SEO:** Helps search engines understand webpage structure.
3. **Accessibility:** Helps screen readers understand page sections.
4. **Maintainability:** Makes code easier to maintain and manage.
5. **Structure:** Provides meaningful organization to webpage content.

---

## 2. Semantic vs Non-Semantic Elements

### Non-Semantic Elements

Non-semantic elements do not describe the meaning of their content.

Examples:

- `<div>`
- `<span>`

```html
<div class="header">
    <h1>My Website</h1>
</div>

<div class="footer">
    Footer Content
</div>
```

Here, `<div>` only acts as a container. It does not indicate whether the content represents a header or footer.

### Semantic Elements

Semantic elements clearly describe their purpose.

```html
<header>
    <h1>My Website</h1>
</header>

<footer>
    Footer Content
</footer>
```

Here, the browser and developers can understand the purpose of each section.

### Difference

| Non-Semantic | Semantic |
| --- | --- |
| `<div>` | `<header>` |
| `<div>` | `<footer>` |
| `<div>` | `<nav>` |
| `<div>` | `<article>` |
| `<div>` | `<section>` |

**Remember:** Use `<div>` when no suitable semantic element describes the content.

---

## 3. Header Element (`<header>`)

The `<header>` element represents introductory content for a webpage or a particular section.

It commonly contains:

- Website logo
- Website title
- Main heading
- Introduction
- Navigation-related content

### Example

```html
<header>
    <h1>My Website</h1>
    <p>Welcome to my website.</p>
</header>
```

**Important Points:**

- A webpage can have multiple `<header>` elements.
- A `<header>` can be used inside an `<article>` or `<section>`.
- It does not necessarily represent the entire website header.

---

## 4. Footer Element (`<footer>`)

The `<footer>` element represents footer information for a webpage or a section.

It commonly contains:

- Copyright information
- Contact details
- Author information
- Related links
- Additional information

### Example

```html
<footer>
    <p>&copy; 2027 Aditya. All rights reserved.</p>
</footer>
```

### Understanding the Copyright Symbol

```html
&copy;
```

Displays the copyright symbol: ©

---

## 5. Navigation Element (`<nav>`)

The `<nav>` element represents a section containing important navigation links.

It is commonly used for website menus.

### Example

```html
<nav>
    <ul>
        <li><a href="#">Home</a></li>
        <li><a href="#">About Us</a></li>
        <li><a href="#">Contact Us</a></li>
    </ul>
</nav>
```

### Explanation

| Tag | Purpose |
| --- | --- |
| `<nav>` | Defines the navigation section. |
| `<ul>` | Creates an unordered list. |
| `<li>` | Defines a list item. |
| `<a>` | Creates a hyperlink. |

**Important:** Use `<nav>` for major navigation blocks, not every group of links on a webpage.

---

## 6. Article Element (`<article>`)

The `<article>` element represents independent, self-contained content.

It is commonly used for:

- Blog posts
- News articles
- Forum posts
- Product reviews
- Individual posts

### Example

```html
<article>
    <h1>Introduction to HTML</h1>

    <p>
        HTML is used to create and structure web pages.
    </p>
</article>
```

**Important Points:**

- An article should make sense independently.
- It can contain its own header and footer.
- Multiple article elements can exist on one webpage.

---

## 7. Section Element (`<section>`)

The `<section>` element represents a thematic grouping of related content.

It is generally used to divide a webpage into meaningful sections.

### Example

```html
<section>
    <h2>About HTML</h2>

    <p>
        HTML stands for HyperText Markup Language.
    </p>
</section>

<section>
    <h2>About CSS</h2>

    <p>
        CSS is used to style web pages.
    </p>
</section>
```

**Important Points:**

- A section groups related content.
- It generally has a heading.
- Use it when the content forms a meaningful section of the document.

### Article vs Section

| Article | Section |
| --- | --- |
| Represents independent content. | Represents a thematic grouping. |
| Can stand alone. | Usually belongs to a larger page or content structure. |
| Example: Blog post. | Example: About section. |

---

## 8. Hgroup Element (`<hgroup>`)

The `<hgroup>` element groups a heading with related secondary content, such as a subtitle.

### Example

```html
<header>
    <hgroup>
        <h1>My Website</h1>
        <p>Learn Web Development</p>
    </hgroup>
</header>
```

**Important Points:**

- Used to group a heading and related subtitle content.
- Can contain heading elements and supporting paragraph content.
- It does not replace `<header>`.

---

## 9. Time Element (`<time>`)

The `<time>` element represents a date, time, or duration.

The `datetime` attribute provides a machine-readable value.

### Example

```html
<h4>
    <time datetime="2027-01-01">
        January 1st, 2027
    </time>
</h4>
```

### Explanation

| Attribute | Description |
| --- | --- |
| `<time>` | Represents a date or time. |
| `datetime` | Specifies the machine-readable date or time. |

**Important:** The visible text and the `datetime` value should represent the same date or time.

---

## 10. Code Element (`<code>`)

The `<code>` element represents a fragment of computer code.

It is useful when displaying programming examples inside a webpage.

### Example

```html
<section>
    <h2>JavaScript Example</h2>

    <code>
        console.log("Aditya");
    </code>
</section>
```

**Output:**

`console.log("Aditya");`

### Important Points

- Used to represent programming code.
- Browsers generally display it using a monospace font.
- For multi-line code examples, it is commonly combined with `<pre>`.

### Pre and Code Together

```html
<pre>
    <code>
        function greet() {
            console.log("Hello Aditya");
        }
    </code>
</pre>
```

- `<pre>` preserves whitespace and line breaks.
- `<code>` identifies the content as programming code.

---

## 11. Address Element (`<address>`)

The `<address>` element represents contact information for the author or owner of a document or article.

It can contain:

- Email address
- Website
- Physical mailing address
- Contact information

### Example

```html
<footer>
    <address>
        Hyderabad, Telangana, India
        <br>
        Email: aditya@gmail.com
    </address>
</footer>
```

**Important:** `<address>` is not intended for every random physical address. It should represent contact information related to the nearest article or document.

---

## 12. Main Element (`<main>`)

The `<main>` element represents the primary content of a webpage.

It contains the central content that is unique to that page.

### Example

```html
<body>

    <header>
        <h1>My Website</h1>
    </header>

    <nav>
        <a href="#">Home</a>
        <a href="#">About</a>
    </nav>

    <main>
        <h2>Welcome</h2>
        <p>This is the main content of my webpage.</p>
    </main>

    <footer>
        <p>&copy; 2027 Aditya</p>
    </footer>

</body>
```

**Important Points:**

- Normally, a webpage has one visible `<main>` element.
- It should contain the primary content.
- Repeated content such as common navigation and footer information should generally stay outside it.

---

## 13. Aside Element (`<aside>`)

The `<aside>` element represents content that is indirectly related to the main content.

It is commonly used for:

- Sidebars
- Related articles
- Advertisements
- Additional resources
- Author information

### Example

```html
<main>
    <article>
        <h2>Introduction to HTML</h2>
        <p>HTML is a markup language.</p>
    </article>

    <aside>
        <h3>Related Topics</h3>
        <ul>
            <li>CSS</li>
            <li>JavaScript</li>
        </ul>
    </aside>
</main>
```

---

## 14. Complete Semantic HTML Example

The following example combines the semantic elements covered in this lesson.

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Semantic HTML</title>
</head>

<body>

    <!-- Website Header -->
    <header>
        <hgroup>
            <h1>My Website</h1>
            <p>Learn Web Development</p>
        </hgroup>
    </header>

    <!-- Navigation -->
    <nav>
        <ul>
            <li><a href="#">Home</a></li>
            <li><a href="#">About Us</a></li>
            <li><a href="#">Contact Us</a></li>
        </ul>
    </nav>

    <!-- Main Content -->
    <main>

        <!-- Independent Article -->
        <article>

            <header>
                <h2>Introduction to HTML</h2>

                <p>
                    Published on
                    <time datetime="2027-01-01">
                        January 1, 2027
                    </time>
                </p>
            </header>

            <section>
                <h3>What is HTML?</h3>

                <p>
                    HTML is used to structure web pages.
                </p>
            </section>

            <section>
                <h3>JavaScript Example</h3>

                <pre><code>
console.log("Aditya");
                </code></pre>
            </section>

            <footer>
                <p>Written by Aditya</p>
            </footer>

        </article>

        <!-- Related Content -->
        <aside>
            <h3>Related Topics</h3>

            <ul>
                <li>CSS</li>
                <li>JavaScript</li>
                <li>React</li>
            </ul>
        </aside>

    </main>

    <!-- Website Footer -->
    <footer>

        <address>
            Hyderabad, Telangana, India
        </address>

        <p>&copy; 2027 Aditya. All rights reserved.</p>

    </footer>

</body>
</html>
```

# HTML – Media Elements and Accessibility (ARIA)

## 1. What are HTML Media Elements?

HTML Media Elements allow us to display and play multimedia content directly on a webpage.

Media includes:

- Images
- Audio
- Video
- External webpages
- Embedded multimedia content

HTML provides built-in elements to handle these media files without requiring external plugins.

### Common HTML Media Elements

| Element | Purpose |
| --- | --- |
| `<img>` | Displays images. |
| `<video>` | Embeds video content. |
| `<audio>` | Embeds audio content. |
| `<source>` | Specifies alternative media sources. |
| `<track>` | Adds subtitles or captions to media. |
| `<iframe>` | Embeds another webpage or external content. |
| `<picture>` | Provides multiple image sources for different conditions. |

---

## 2. HTML Image Element (`<img>`)

The `<img>` element is used to display images on a webpage.

### Syntax

```html
<img src="image.png" alt="Image description">
```

### Example

```html
<img
    src="./image.png"
    width="300"
    alt="HTML Image"
    title="Image"
>
```

### Explanation

| Attribute | Description |
| --- | --- |
| `src` | Specifies the image path or URL. |
| `alt` | Provides alternative text for accessibility. |
| `width` | Defines the image width. |
| `height` | Defines the image height. |
| `title` | Provides additional information, commonly displayed as a tooltip. |

### Important Points

- `<img>` is a void element.
- It does not require a closing tag.
- Always provide meaningful `alt` text for informative images.
- Use `alt=""` for decorative images.

---

## 3. HTML Video Element (`<video>`)

The `<video>` element is used to embed and play video files directly on a webpage.

### Basic Syntax

```html
<video src="./video.mp4"></video>
```

However, without controls, users may not have a convenient way to play or pause the video.

### Example with Controls

```html
<video
    src="./video.mp4"
    width="500"
    controls
>
</video>
```

### Important Video Attributes

| Attribute | Description |
| --- | --- |
| `src` | Specifies the video file location. |
| `controls` | Displays video controls such as play, pause and volume. |
| `autoplay` | Automatically starts the video when permitted by the browser. |
| `muted` | Mutes the video audio. |
| `loop` | Replays the video automatically after it ends. |
| `poster` | Displays an image before the video starts. |
| `width` | Specifies video width. |
| `height` | Specifies video height. |
| `preload` | Gives the browser a hint about loading video data. |

### Example

```html
<video
    src="./video.mp4"
    width="500"
    controls
    muted
    loop
    poster="./thumbnail.png"
>
</video>
```

### Using Multiple Video Sources

The `<source>` element allows us to provide multiple video formats.

```html
<video width="500" controls>

    <source src="./video.mp4" type="video/mp4">

    <source src="./video.webm" type="video/webm">

    Your browser does not support HTML video.

</video>
```

**Why use multiple sources?**

Different browsers and devices may support different video formats. Providing alternatives improves compatibility.

---

## 4. HTML Audio Element (`<audio>`)

The `<audio>` element is used to embed audio files on a webpage.

Examples:

- Music
- Podcasts
- Voice recordings
- Audio lessons
- Sound effects

### Basic Syntax

```html
<audio src="./audio.mp3"></audio>
```

### Example with Controls

```html
<audio
    src="./audio.mp3"
    controls
>
</audio>
```

### Important Audio Attributes

| Attribute | Description |
| --- | --- |
| `src` | Specifies the audio file location. |
| `controls` | Displays audio playback controls. |
| `autoplay` | Automatically starts audio when permitted. |
| `muted` | Mutes the audio. |
| `loop` | Repeats the audio after it finishes. |
| `preload` | Provides a hint about loading audio data. |

### Multiple Audio Sources

```html
<audio controls>

    <source src="./audio.mp3" type="audio/mpeg">

    <source src="./audio.ogg" type="audio/ogg">

    Your browser does not support HTML audio.

</audio>
```

---

## 5. Difference Between Audio and Video

| Audio | Video |
| --- | --- |
| `<audio>` | `<video>` |
| Used to play sound. | Used to play visual and audio content. |
| Does not display video frames. | Displays video frames. |
| Supports audio formats. | Supports video formats. |
| Example: MP3, OGG. | Example: MP4, WebM. |

---

## 6. HTML Source Element (`<source>`)

The `<source>` element specifies alternative media resources for elements such as:

- `<audio>`
- `<video>`
- `<picture>`

It is a void element and does not require a closing tag.

### Example

```html
<video controls width="500">

    <source src="./video.mp4" type="video/mp4">

    <source src="./video.webm" type="video/webm">

</video>
```

### Important Attributes

| Attribute | Description |
| --- | --- |
| `src` | Specifies the media file location. |
| `type` | Specifies the media MIME type. |
| `media` | Specifies media conditions, commonly used with `<picture>`. |
| `srcset` | Specifies image source candidates when used with `<source>` inside `<picture>`. |

---

## 7. HTML Track Element (`<track>`)

The `<track>` element is used to add subtitles, captions, descriptions, or other timed text to audio and video.

### Example

```html
<video controls width="500">

    <source src="./video.mp4" type="video/mp4">

    <track
        src="./subtitles.vtt"
        kind="subtitles"
        srclang="en"
        label="English"
        default
    >

</video>
```

### Important Attributes

| Attribute | Description |
| --- | --- |
| `src` | Specifies the subtitle or caption file. |
| `kind` | Specifies the type of track. |
| `srclang` | Specifies the language. |
| `label` | Provides a readable track name. |
| `default` | Marks a track as the default track. |

Common `kind` values:

- `subtitles`
- `captions`
- `descriptions`
- `chapters`
- `metadata`

**Note:** Subtitle and caption files commonly use the WebVTT (`.vtt`) format.

---

## 8. HTML Iframe Element (`<iframe>`)

The `<iframe>` element is used to embed another webpage or external content inside the current webpage.

Common use cases:

- Embedding YouTube videos.
- Displaying Google Maps.
- Embedding external webpages.
- Integrating supported third-party content.

### Example

```html
<iframe
    src="https://example.com"
    width="600"
    height="400"
    title="Example Website"
>
</iframe>
```

### Important Attributes

| Attribute | Description |
| --- | --- |
| `src` | Specifies the URL of the embedded resource. |
| `width` | Specifies the iframe width. |
| `height` | Specifies the iframe height. |
| `title` | Provides an accessible description. |
| `loading` | Controls loading behavior, such as `lazy`. |
| `allow` | Specifies permissions for supported features. |
| `sandbox` | Applies additional restrictions to embedded content. |

**Important:** Always provide a meaningful `title` for an iframe. Only embed trusted content and use appropriate security restrictions.

---

# 9. What is ARIA?

ARIA stands for:

**Accessible Rich Internet Applications.**

ARIA is a set of attributes that helps make web applications more accessible to people who use assistive technologies such as screen readers.

It provides additional information about HTML elements, especially when standard HTML does not fully communicate their purpose or state.

### Why Do We Use ARIA?

ARIA helps:

1. Improve accessibility.
2. Provide additional information to screen readers.
3. Describe interactive components.
4. Communicate the state of UI elements.
5. Make custom components more understandable.

### Important Point

ARIA does not change the visual appearance or automatically add functionality to an element.

It provides accessibility information to assistive technologies.

---

## 10. Common ARIA Attributes

| Attribute | Description |
| --- | --- |
| `aria-label` | Provides an accessible name. |
| `aria-labelledby` | Uses another element's text as the accessible name. |
| `aria-describedby` | Connects an element to additional descriptive information. |
| `aria-hidden` | Hides content from the accessibility tree. |
| `aria-expanded` | Indicates whether a collapsible element is expanded. |
| `aria-checked` | Communicates the checked state of supported controls. |
| `aria-disabled` | Communicates that an element is disabled. |
| `aria-live` | Announces dynamic content changes to assistive technologies. |
| `role` | Identifies the purpose of an element when necessary. |

---

## 11. ARIA Examples

### A. aria-label

Used to provide an accessible name to an element.

```html
<button aria-label="Close menu">
    X
</button>
```

A screen reader can announce the button as "Close menu".

### B. aria-hidden

Used to hide an element from the accessibility tree.

```html
<div aria-hidden="true">
    Decorative Icon
</div>
```

The element is visually present but hidden from screen readers.

**Important:** Do not use `aria-hidden="true"` on focusable elements or their ancestors when users can still interact with them.

### C. aria-expanded

Indicates whether a collapsible element is expanded or collapsed.

```html
<button aria-expanded="false">
    Show More
</button>
```

When the associated content is expanded, JavaScript should update the value to `true`.

### D. aria-describedby

Connects an input field with additional descriptive information.

```html
<label for="password">
    Password:
</label>

<input
    type="password"
    id="password"
    aria-describedby="password-help"
>

<p id="password-help">
    Password must contain at least 8 characters.
</p>
```

### E. aria-live

Helps screen readers announce dynamic content updates.

```html
<div aria-live="polite">
    Your form has been submitted successfully.
</div>
```

The `polite` value generally announces updates when the screen reader can do so without interrupting the current announcement.

---

## 12. Semantic HTML vs ARIA

| Semantic HTML | ARIA |
| --- | --- |
| Provides built-in meaning and structure. | Adds accessibility information. |
| Uses elements such as `<button>` and `<nav>`. | Uses attributes such as `aria-label` and `aria-expanded`. |
| Provides native browser behavior. | Does not automatically create functionality. |
| Should be preferred when appropriate. | Used when additional accessibility information is needed. |

### Important Rule

**First Rule of ARIA:** If a native HTML element already provides the required semantics and functionality, prefer using it instead of creating a custom element with ARIA.

For example:

```html
<!-- Preferred -->
<button type="button">
    Submit
</button>
```

Instead of:

```html
<!-- Avoid when a native button is suitable -->
<div role="button" tabindex="0">
    Submit
</div>
```

A custom `div` button requires additional keyboard and interaction behavior.

---

# 13. Complete HTML Media Example

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>HTML Media and Accessibility</title>
</head>

<body>

    <h1>This is Media Learning</h1>

    <!-- Image -->
    <section>
        <h2>Image Example</h2>

        <img
            src="./image.png"
            width="300"
            alt="HTML learning image"
            title="HTML Image"
        >
    </section>

    <!-- Video -->
    <section>
        <h2>Video Example</h2>

        <video width="500" controls poster="./thumbnail.png">

            <source
                src="./video.mp4"
                type="video/mp4"
            >

            Your browser does not support HTML video.

        </video>
    </section>

    <!-- Audio -->
    <section>
        <h2>Audio Example</h2>

        <audio controls>

            <source
                src="./audio.mp3"
                type="audio/mpeg"
            >

            Your browser does not support HTML audio.

        </audio>
    </section>

    <!-- Iframe -->
    <section>
        <h2>Iframe Example</h2>

        <iframe
            src="https://example.com"
            width="500"
            height="300"
            title="Example Website"
            loading="lazy"
        ></iframe>
    </section>

    <!-- Accessibility -->
    <section>
        <h2>ARIA Example</h2>

        <button aria-label="Close menu">
            X
        </button>

    </section>

</body>
</html>
```





