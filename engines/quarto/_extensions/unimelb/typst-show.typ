#show: doc => project(
  title: [$title$],
  author: "$for(by-author)$$it.name.literal$$sep$, $endfor$",
  date: [$date$],
  college: [$thesis.school$],
  degree: [$thesis.degree$],
  university: [$thesis.university$],
  department: [$thesis.department$],
  supervisors: [$thesis.supervisors$],
  toc: $if(toc)$true$else$false$endif$,
  lof: $if(lof)$true$else$false$endif$,
  lot: $if(lot)$true$else$false$endif$,
  doc,
)
