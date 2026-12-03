//Here we create a list of out 7 grocery items we want to use from our store's inventory using "const inventory." Const is a constant, Also known as an array in this example. 
const inventory = ["Milk", "Bread", "Eggs", "Rice", "Apples", "Cheese", "Beef"];

//Here this handles our console output, in this case the top would start with "Store Inventory". This functions as a header in this scenerio. 
console.log("Store Inventory:");

//Here is a loop, that loops our index starting at 0 and works through every item we defined above in our array. Every item will be printed as it works through the function.
for (let i = 0; i < inventory.length; i++) {
  //Here we add 1 to the index starting at zero. This allows us to start at the 1 when we start listing our array in the console output.
  console.log(`${i + 1}. ${inventory[i]}`);
}