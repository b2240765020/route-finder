from sys import argv

# function to calculate movement cost
def calculating_cost(field,costs,a,b):
    rows=len(field)
    columns=len(field[0])
    hor_ver=[(0,1),(0,-1),(1,0),(-1,0)] #horizontal and vertical directions
    diagonal=[(1, 1), (1, -1), (-1, 1), (-1, -1)] #diagonal directions
    for x,y in hor_ver:
        if 0<=a+x<rows and 0<=b+y<columns and field[a+x][b+y]==0:   #checking horizontal and vertical directions for cost
            return costs[2]
    for x,y in diagonal:
        if 0<=a+x<rows and 0<=b+y<columns and field[a+x][b+y]==0:   #checking diagonal directions for cost
            return costs[1]
    return costs[0]

# recursion function to find the route with the lowest cost
def finding_shortest_route(field,costs,a,b,visited,total_cost,routes):
    if b==len(field[0])-1:
        return visited[:],total_cost  # base case: if it's in the last column

    best_path, min_cost = None, float("inf")
    # trying right direction
    if b+1<len(field[0]) and field[a][b+1]==1 and (a, b + 1) not in visited:
        move_cost= calculating_cost(field, costs, a, b + 1)
        if total_cost + move_cost < routes[a][b+1]:    # this makes sure we don't explore paths that are more expensive than the one that already found.
            visited.append((a,b+1))
            routes[a][b+1] = total_cost + move_cost  #updating the min cost to reach the right cell
            new_path,new_cost=finding_shortest_route(field,costs,a,b+1,visited,total_cost+move_cost,routes)
            visited.pop()  # this is for backtracking, it allows other potential paths to be found
            if new_cost < min_cost:
                best_path, min_cost = new_path, new_cost

    #trying up direction
    if a != 0 and field[a - 1][b] == 1 and (a - 1, b) not in visited:
        move_cost= calculating_cost(field, costs, a - 1, b)
        if total_cost+move_cost< routes[a-1][b]:
            visited.append((a - 1, b))
            routes[a-1][b]=total_cost+move_cost   #updating the min cost to reach the up cell
            new_path, new_cost = finding_shortest_route(field, costs, a - 1, b,visited,total_cost+move_cost,routes)
            visited.pop()
            if new_cost < min_cost :
                best_path, min_cost = new_path, new_cost

    #trying down direction
    if  a!=len(field)-1 and field[a+1][b]==1 and (a+1,b) not in visited:
        move_cost= calculating_cost(field, costs, a + 1, b)
        if total_cost+move_cost< routes[a+1][b]:
            visited.append((a+1, b))
            routes[a+1][b] = total_cost+move_cost  # updating the min cost to reach the down cell
            new_path,new_cost=finding_shortest_route(field,costs,a+1,b,visited,total_cost+move_cost,routes)
            visited.pop()
            if new_cost < min_cost :       # if the cost of the new path less than min cost update path and cost
                best_path, min_cost = new_path, new_cost

    #trying left direction
    if 0<=b-1<len(field[0]) and field[a][b-1]==1 and (a,b-1) not in visited:
        move_cost = calculating_cost(field, costs, a, b - 1)
        if total_cost+move_cost < routes[a][b-1]:
            visited.append((a, b - 1))
            routes[a][b-1] = total_cost+move_cost   # updating the min cost to reach the left cell
            new_path,new_cost=finding_shortest_route(field,costs,a,b-1,visited,total_cost+move_cost,routes)
            visited.pop()
            if new_cost < min_cost :
                best_path, min_cost = new_path, new_cost

    return best_path,min_cost


def route():
    f_in = open(argv[1])
    f_out = open(argv[2], "w")
    costs=f_in.readline()
    costs=costs.split()
    a = 0
    for item in costs:
        costs[a] = int(item)    # making the items integer
        a += 1

    field=f_in.readlines()
    i=0
    for line in field:          # for example field=[[1,0,1,1],[0,1,1,1]...]
        line=line.split()
        field[i]=line
        i+=1
    for line in field:
        b = 0
        for item in line:
            line[b]=int(item)    #  making the items integer
            b+=1

    shortest_path, shortest_cost = None, float("inf")  # making the cost infinity
    routes=[]
    for x in range(len(field)):
        each_line=[float("inf")]*len(field[0])
        routes.append(each_line)

    for a in range(len(field)):
        if field[a][0]==1:   # start only from cells that are 1
            visited = [(a, 0)]
            total_cost = calculating_cost(field, costs, a, 0)
            routes[a][0]=total_cost
            path,cost=finding_shortest_route(field,costs,a,0,visited,total_cost,routes)
            if path is not None and cost < shortest_cost:
                shortest_path, shortest_cost = path, cost


    if shortest_path is not None:    # checking if there is a possible path
        for x,y in shortest_path:
            field[x][y]="X"   # marking the path in the field with "X"
        for line in field:
            a=0
            for item in line:
                item=str(item)    # making the items string
                line[a]=item
                a+=1
        i=0
        for line in field:
            line=" ".join(line)
            field[i]=line
            i+=1

        f_out.write(f"Cost of the route: {shortest_cost}\n")
        for i,line in enumerate(field):
            if i==len(field)-1:
                f_out.write(f"{line}")   # removing the last new line
            else:
                f_out.write(f"{line}\n")
    else:
        f_out.write("There is no possible route!")

def main():
    route()

if __name__ == "__main__":
    main()



