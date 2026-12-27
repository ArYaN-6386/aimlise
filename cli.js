#!/usr/bin/env node
const fs = require('fs')
const path = require('path')
const names = [
  'Breadth-First Search (BFS) and Depth-First Search (DFS)',
  'A* Search',
  'California Housing Histograms, Box Plots and Outliers',
  'Correlation Matrix, Heatmap and Pair Plot',
  'Principal Component Analysis (PCA) on Iris',
  'Find-S Algorithm',
  'k-Nearest Neighbors (KNN) Classification',
  'Locally Weighted Regression',
  'Linear and Polynomial Regression',
  'Decision Tree Classification on Breast Cancer Data',
  'Tic-Tac-Toe Using Minimax',
  'Surveillance Tower Placement Using Backtracking (Eight Queens)',
  'Olivetti Face Recognition Using Naive Bayes',
  'K-Means Clustering on Wisconsin Breast Cancer Data'
]
const args = process.argv.slice(2)
const id = args[0]
if (args.length === 1 && id === 'list') {
  names.forEach((name, i) => console.log((i + 1) + '. ' + name))
} else if (args.length === 1 && /^[1-9][0-9]*$/.test(id) && Number(id) <= names.length) {
  process.stdout.write(fs.readFileSync(path.join(__dirname, 'programs', id + '.py')))
} else {
  console.error('Usage: aiml list | aiml <1-14>')
  process.exitCode = 1
}
