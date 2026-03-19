class shape :
    def __init__(self,color , is_filled):
        self.color = color
        self.is_filled = is_filled
    

class circle(shape):
    def __init__(self,color , is_filled , radius):
        super().__init__(color , is_filled)
        self.radius = radius
        

class square(shape):
    def __init__(self,color , is_filled  ,width):
        super().__init__(color , is_filled)
        self.width = width
        
        
class triangle(shape):
    def __init__(self,color , is_filled ,width ,height):
        super().__init__(color , is_filled)
        self.width = width
        self.height = height
        
        
circle = circle(color = "red" , is_filled = True , radius = 5)
square = square(color = "blue" , is_filled = False , width = 6)
triangle = triangle(color = "yellow" , is_filled = True ,width = 7, height = 8)


print(square.color)
print(square.is_filled)
print(square.width)
# print(triangle.height)
# print(triangle.radius)