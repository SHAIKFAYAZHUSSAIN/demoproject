ans =[]
rows = len(land)
cols = len(land[0])

for i in range(rows):
    for j in range(cols):
        if land[i][j]==1:
            right = j
            while right < cols and land[i][right]==1:
                right +=1
            right -=1

            bottom = i
            while bottom < rows and land[bottom][j]==1:
                bottom+=1
            bottom -=1
ans.append([i,j,bottom,right])
for r in range(i, bottom + 1):
    for c in range(j, right + 1):
        land[r][c] = 0