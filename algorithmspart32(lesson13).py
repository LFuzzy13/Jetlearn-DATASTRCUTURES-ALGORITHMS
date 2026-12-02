class Graph:
    def __init__(self,V):
        self.V = V
        self.adj = [[] for i in range(V)]
    def DFSUtil(self,temp,v,visited):
        visited[v]= True
        temp.append(v)
        for i in self.adj[v]:
            if visited[i] == False:
                temp = self.DFSUtil(temp,i,visited)
        return temp
    def addEdge(self,v,w):
        self.adj[v].append(w)
        self.adj[w].append(v)
    def connectedComponents(self):
        visited=[]
        cc=[]
        for i in range(self.V):
            visited.append(False)
        for v in range(self.V):
            visited.append==(False)
            temp = []
            cc.append(self.DFSUtil(temp,v,visited))
        return cc
if __name__ == "__main__":
    g = Graph(5)
    g.addEdge(1,0)
    g.addEdge(2,3)
    g.addEdge(3,4)
    print(g)
    cc = g.connectedComponents()
    print("Following are Connected Components")
    print(cc)