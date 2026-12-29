//1
let arr1=[10,20,30,40,50];
const number1=arr1.every((n,index,arr1)=>
{
    return n%2===0;
});
console.log(number1);
let arr=[10,20,30,40,50];
const number=arr.some((num,index,arr)=>
{
    return num%2===0;
});
console.log(number);
let result=arr1.concat(arr);
console.log(result);
const arr2=[10,20,30,40,50];
const employees=[
    { id:101,name:"john",salary:25000,experience:2 },
    { id:102,name:"jane",salary:30000,experience:3 },
    { id:103,name:"doe",salary:40000,experience:5 }
];
const findEnp=employees.some((employee)=>{
    return employee.salary>50000;
});
console.log(findEnp);
exp=[]
const findEmp=employees.filter((employee)=>{
    if(employee.salary>25000){
        exp.push(employee);
    }
});
console.log(exp);
const findEp=employees.find((employee)=>{
    return employee.salary>25000;
});
console.log(findEp.name);
const find1=employees.findIndex((employee)=>{
    return employee.salary>25000;
});
console.log(find1);
const find2=employees.reduce((acc,employee)=>{
    if(employee.salary>acc.salary){
        return employee;
    }
    return acc;
},{
    name:"",
    experience:0,
    salary:0
});
console.log(find2.name);
const maps=employees.map((employee)=>{
    return {
        id:employee.id,
        name:employee.name,
        experience:employee.experience,
        salary:employee.salary,
        annual:employee.salary*12,
        bonus:employee.salary*0.1

    };
});
console.log(maps);
const b=(employees)=>{employees.forEach((employee)=>{
    if(employee.name.length>3){
        console.log(employee.name);
    }
})};
b(employees);

const li=employees.findLastIndex((employee)=>
{
    return employee.experience>1;
});
console.log(li);

console.log(result.pop());
console.log(result.shift());
console.log(result.unshift(12));

employees.push({id:106,name:"Pranati",salary:100000,experience:4});
console.log(employees);
console.log(employees.pop());
console.log(employees.shift());
console.log(employees.unshift({id:107,name:"SnR",salary:10000,experience:1}));
console.log(employees.reverse());

result.sort((element1,element2)=>{
    return element1-element2;
});
console.log(result);
console.log(Array.isArray(employees));
console.log(result.includes(13));
console.log(result.splice(2,2));  
console.log(result.slice(1,2));
console.log(arr.join(arr1));