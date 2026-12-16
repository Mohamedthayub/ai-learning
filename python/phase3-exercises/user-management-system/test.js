const users = [
    {
        "Id": 1,
        "Name": "Aakib",
        "Email": "aakib@gmail.com",
        "Age": 12,
        "Role": "children"
    },
    {
        "Id": 2,
        "Name": "Basha",
        "Email": "basha@gmail.com",
        "Age": 25,
        "Role": "Master"
    }
]

const givenid = 2
const findUser = users.filter((user) => {
    return user.Id == givenid
})
console.log(findUser);