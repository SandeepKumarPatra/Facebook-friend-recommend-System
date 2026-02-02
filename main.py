
class FacebookFredRecom:
    def __init__(self):
        self.graph={}

    def AddVertices(self,Vertices):
        if Vertices not in self.graph:
            self.graph[Vertices]=[]
    def AddEdge(self,V1,V2):
        if V1 not in self.graph:
            self.AddVertices(V1)
        if V2 not in self.graph:
            self.AddVertices(V2)
        self.graph[V1].append(V2)
        self.graph[V2].append(V1)
    def display(self):
        print(self.graph)
    def recomend(self,Vertices):
        if Vertices in self.graph:
            for v in self.graph[Vertices]:
                for vr in self.graph[v]:
                    if vr in self.graph and vr!=Vertices:
                        print("Recommend",vr)


obj=FacebookFredRecom()
obj.AddEdge("sandeep","gagan")
obj.AddEdge("gagan","lulu")  

obj.display()
obj.recomend("sandeep")
