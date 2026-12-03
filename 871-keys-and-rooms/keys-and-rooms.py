class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited = set()
        i = 0
        j = 0
        temp = set()
        visited.update(rooms[i])
        while(i<(len(rooms)-1)):
            # print("First visited:",visited)
            for j in visited:
                # print(f"Appending room {j} and it's elements {rooms[j]}")
                temp.update(rooms[j])
            visited.update(temp)
            temp = set()
            # print("Updated visited:",visited)
            i = i+1
        for i in range(1,len(rooms)):
            if i not in visited:
                return False
        return True