// This is the start of our script. We use the "function" to read the value of assignedScore, and compare using if and else if, with the last one on line 13 just being else, since it is the last and final outcome of all possibilites.  That being less than 60. Everything else's ranges are defined by less than or equal to opporators.


function assignedScore(score) {
  if (score >= 90) {
    return `A score of ${score} earns an A grade.`;
  } else if (score >= 80) {
    return `A score of ${score} earns a B grade.`;
  } else if (score >= 70) {
    return `A score of ${score} earns a C grade.`;
  } else if (score >= 60) {
    return `A score of ${score} earns a D grade.`;
  } else {
    return `A score of ${score} earns an F grade.`;
  }
}
// This is our alert box that pops up with the corrosponding output for our given score. In this example it's set at 78 which lands in the grade letter C range. 
alert(assignedScore(78));