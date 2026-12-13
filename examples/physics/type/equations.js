for (const line of document.querySelectorAll('.equation')) {
  if (window.katex) {
    katex.render(line.textContent.trim(),line,{displayMode:true,throwOnError:true});
  }
}
