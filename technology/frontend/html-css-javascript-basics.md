# HTML, CSS & JavaScript Basics

> HTML gives a page structure, CSS gives it style, JavaScript gives it behaviour. Together they build every website.
> **Difficulty:** Beginner | **Time:** ~60 minutes | **Prerequisites:** a text editor and a browser

## 1. Introduction — what is it?
HTML (HyperText Markup Language) marks up content with tags like `<h1>` and `<p>`. CSS (Cascading Style Sheets) controls layout, colour and spacing. JavaScript is the programming language of the browser: clicks, forms, data fetching, games.

## 2. Purpose — why does it exist?
Before standards, every browser invented its own rules. HTML/CSS/JS are open standards so one page works everywhere, on a phone in Jharsuguda or a laptop in Berlin.

## 3. Real-world applications
Shop websites, learning games, dashboards, booking pages — if it opens in a browser, these three built it.

## 4. How it works
The browser downloads HTML, builds a tree of elements (the DOM), applies CSS rules to style them, then runs JavaScript which can read and change the DOM in response to events.

## 5. Architecture
`index.html` (structure) + `styles.css` (presentation) + `app.js` (behaviour). Keep them separate: easier to debug, cache and reuse.

## 6. Popular tools
| Tool | What it does | Link |
|---|---|---|
| MDN Web Docs | Official reference and learning paths | [mdn/content](https://github.com/mdn/content/) |
| Browser DevTools | Inspect elements, console, network | Built into Chrome/Firefox |

## 7. Implementation
Create three files, link CSS in `<head>`, load JS with `defer` at the end, open the page, then change one thing at a time and refresh.

## 8. Code example
```html
<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>My Shop</title>
<style>body{font-family:system-ui}h1{color:#0b6e4f}</style></head>
<body><h1>Vinayaka Textile</h1><button id="offer">Show offer</button>
<p id="msg"></p>
<script>
document.getElementById('offer').addEventListener('click',()=>{
  document.getElementById('msg').textContent='New saree collection is live.';
});
</script></body></html>
```
Save as `index.html` and open it in a browser. Click the button.

## 9. Best practices
Semantic tags (`header`, `main`, `button`), alt text on images, mobile-first CSS, one `<h1>` per page, test on a real phone.

## 10. Common mistakes
Using `<div>` for everything, inline styles everywhere, forgetting `alt`, blocking the page with scripts in `<head>`, designing desktop-only.

## 11. Security considerations
Never insert untrusted text with `innerHTML` (cross-site scripting); use `textContent`. Validate input on the server too — browser checks are only user experience.

## 12. Performance considerations
Compress images, minify CSS/JS in production, avoid huge frameworks for a landing page, measure with browser DevTools before optimising.

## 13. Project ideas
- **Beginner:** personal profile page.
- **Intermediate:** shop catalogue with search filter in JS.
- **Advanced:** accessible multi-page site with offline support.

## 14. Learning resources
- [MDN Web Docs content](https://github.com/mdn/content/) — reference and beginner learning paths.
- [freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) — interactive practice and projects.

## 15. Further reading
- [Developer Roadmap](https://github.com/nilbuild/developer-roadmap) — frontend path order.
- [REST APIs](../backend/rest-apis.md) — next step: fetching real data.
