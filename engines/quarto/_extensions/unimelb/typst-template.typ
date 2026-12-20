// MIT: derived from the thesis template project() and title-page helpers.
#let show-title-page(title: [], author: "", date: [], college: [], degree: [],
                     university: [], department: [], supervisors: []) = {
  page(header: none, footer: none, numbering: none)[
    #align(center)[
      #v(2cm)
      #text(size: 20pt, weight: "bold", title)
      #v(2cm)
      #text(size: 14pt, author)
      #v(2cm)
      A thesis submitted for the degree of
      #parbreak()
      #degree
      #v(1cm)
      #department
      #parbreak()
      #college
      #parbreak()
      #university
      #v(1cm)
      #date
      #v(1cm)
      Supervisors: #supervisors
    ]
  ]
}

#let project(title: [], author: "", date: [], college: [], degree: [],
             year: "", supervisors: [], wordcount: "", keywords: (),
             bibliography: none, university: [], department: [],
             toc: true, lof: false, lot: false, body) = {
  set document(title: title, author: author, keywords: keywords)
  set text(font: "Libertinus Serif", lang: "en", size: 11pt)
  set par(justify: true, leading: 0.65em, first-line-indent: 1em)
  set heading(numbering: "1.1")
  set page(paper: "a4",
           margin: (left: 3.5cm, right: 2.5cm, top: 2.5cm, bottom: 2.5cm),
           header: context align(right, text(10pt, counter(page).display("1"))))
  show heading.where(level: 1): it => {
    pagebreak(weak: true)
    block(above: 1em, below: 1em)[#align(center, text(size: 16pt, weight: "bold", it))]
  }
  show-title-page(title: title, author: author, date: date, college: college,
                 degree: degree, university: university, department: department,
                 supervisors: supervisors)
  if toc { outline(title: [Contents], indent: 1em); pagebreak() }
  if lof { outline(target: figure.where(kind: image), title: [List of Figures]); pagebreak() }
  if lot { outline(target: figure.where(kind: table), title: [List of Tables]); pagebreak() }
  body
}
