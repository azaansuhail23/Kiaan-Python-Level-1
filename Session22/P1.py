# Step 1 : To create a recursive function 
def Print_Decreasing(n):
    #Base Case : 
    if n==0:
        return 
    
    print(n,end=" ")
    Print_Decreasing(n-1)


# Step 2 : Involke the recursive function with a argument
Print_Decreasing(10)
