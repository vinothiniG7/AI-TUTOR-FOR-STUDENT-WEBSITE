ROADMAPS = {
    'python': {
        'title': 'Python Developer',
        'steps': [
            {
                'title': '1. Python Basics',
                'description': 'Understand variables, data types (int, float, str), operators, and basic input/output.',
                'color': '#3776ab',
                'notes': {
                    'explanation': 'Python is a high-level, interpreted language known for its readability. In this section, you will learn how to store data in variables, the different types of data Python handles, and how to perform basic math and logic operations. You will also learn how to get information from users and display results.',
                    'example': '# Variables and Data Types\nname = "Student"          # String\nage = 20                 # Integer\nprice = 19.99            # Float\nis_learning = True       # Boolean\n\n# Basic Input/Output\nuser_input = input("Enter your name: ")\nprint(f"Hello {user_input}!")\n\n# Basic Arithmetic\na = 15\nb = 4\nprint(f"Addition: {a + b}")\nprint(f"Modulus (Remainder): {a % b}")',
                    'video_links': [
                        {'title': 'Python for Beginners (Mosh)', 'url': 'https://www.youtube.com/watch?v=_uQrJ0TkZlc'},
                        {'title': 'Python Tutorial: Variable & Data Types (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=khKv-8q7YmY'}
                    ],
                    'reading_links': [
                        {'title': 'Official Python Tutorial', 'url': 'https://docs.python.org/3/tutorial/introduction.html'},
                        {'title': 'GeeksforGeeks Python Variables', 'url': 'https://www.geeksforgeeks.org/python-variables/'}
                    ],
                    'exercises': [
                        'Declare three variables: an integer, a float, and a string, and print them.',
                        'Write a program that asks for a Celsius temperature and converts it to Fahrenheit.',
                        'Create a simple calculator that adds two numbers entered by the user.'
                    ],
                    'interview_questions': [
                        'What are the mutable and immutable data types in Python?',
                        'How is data managed in Python? (Reference counting)',
                        'What is the difference between / and // operators?'
                    ]
                }
            },
            {
                'title': '2. Control Flow',
                'description': 'Master if-statements, for loops, while loops, and error handling with try-except.',
                'color': '#ffd343',
                'notes': {
                    'explanation': 'Control flow allows your program to make decisions and repeat actions. "If statements" execute code only if a condition is true. "Loops" (for/while) let you repeat code multiple times. "Try-Except" blocks are crucial for handling errors gracefully without crashing your program.',
                    'example': '# Conditional Logic\nage = 18\nif age >= 18:\n    print("You are an adult.")\nelif age > 12:\n    print("You are a teenager.")\nelse:\n    print("You are a child.")\n\n# Loops\nprint("Counting to 3:")\nfor i in range(1, 4):\n    print(i)\n\n# Error Handling\ntry:\n    number = int(input("Enter a number: "))\n    result = 10 / number\n    print(f"Result: {result}")\nexcept ValueError:\n    print("That was not a valid number!")\nexcept ZeroDivisionError:\n    print("You cannot divide by zero!")',
                    'video_links': [
                        {'title': 'Python Conditionals and Booleans (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=DZwmZ8OtIsI'},
                        {'title': 'Loops and Iterations (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=6iF8Xb7Z3wQ'}
                    ],
                    'reading_links': [
                        {'title': 'Python Control Flow Docs', 'url': 'https://docs.python.org/3/tutorial/controlflow.html'},
                        {'title': 'Real Python: Conditional Statements', 'url': 'https://realpython.com/python-conditional-statements/'}
                    ],
                    'exercises': [
                        'Write a script that takes a number and prints whether it is even or odd.',
                        'Create a loop that prints all prime numbers between 1 and 50.',
                        'Using a while loop, create a simple "Guess the Number" game.'
                    ],
                    'interview_questions': [
                        'What is the difference between break, continue, and pass?',
                        'Does Python have a switch-case statement? (Note: match-case since 3.10)',
                        'What happens if an exception is raised but not caught?'
                    ]
                }
            },
            {
                'title': '3. Data Structures',
                'description': 'Deep dive into Lists, Dictionaries, Sets, and Tuples. Learn list comprehensions.',
                'color': '#3776ab',
                'notes': {
                    'explanation': 'Data structures are used to organize and store data efficiently. Python provides four built-in collection types: Lists (ordered, mutable), Tuples (ordered, immutable), Sets (unordered, unique), and Dictionaries (key-value pairs). List comprehensions offer a concise way to create lists.',
                    'example': '# List Comprehension\nsquares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]\n\n# Dictionary\nstudent = {"name": "Alice", "age": 22}\nprint(student["name"])\n\n# Tuple vs Set\nmy_tuple = (1, 2, 2, 3) # (1, 2, 2, 3)\nmy_set = {1, 2, 2, 3}   # {1, 2, 3}',
                    'video_links': [
                        {'title': 'Lists, Tuples, and Sets (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=W8KRzm-HUcc'},
                        {'title': 'Dictionaries: Working with Key-Value Pairs (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=daefaLgNkw0'}
                    ],
                    'reading_links': [
                        {'title': 'Python Data Structures Tutorial', 'url': 'https://docs.python.org/3/tutorial/datastructures.html'},
                        {'title': 'Real Python: List Comprehensions', 'url': 'https://realpython.com/list-comprehension-python/'}
                    ],
                    'exercises': [
                        'Given a list of numbers, use list comprehension to create a list of only even numbers.',
                        'Create a dictionary where keys are fruit names and values are their prices; then calculate the total cost.',
                        'Remove duplicates from a list using a set.'
                    ],
                    'interview_questions': [
                        'What is the time complexity of searching in a list vs a dictionary?',
                        'Why would you use a tuple instead of a list?',
                        'What is the difference between deep copy and shallow copy?'
                    ]
                }
            },
            {
                'title': '4. Functions & Modules',
                'description': 'Learn to write reusable functions, lambda expressions, and manage imports/modules.',
                'color': '#ffd343',
                'notes': {
                    'explanation': 'Functions are blocks of code that run only when called, promoting reusability. Python uses "def" for standard functions and "lambda" for small, anonymous functions. Modules and Packages allow you to organize your code into multiple files and leverage third-party libraries.',
                    'example': '# Standard Function\ndef greet(name, message="Welcome"):\n    return f"{message}, {name}!"\n\n# Lambda Expression\nadd = lambda x, y: x + y\nprint(add(5, 3))\n\n# Importing Modules\nimport math\nprint(math.sqrt(16))',
                    'video_links': [
                        {'title': 'Functions: Basic and Advanced (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=9Os0o3wzS_I'},
                        {'title': 'Importing Modules and Standard Library (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=CqvZ3vGoGs0'}
                    ],
                    'reading_links': [
                        {'title': 'Defining Functions (Python Docs)', 'url': 'https://docs.python.org/3/tutorial/controlflow.html#defining-functions'},
                        {'title': 'Python Modules Guide', 'url': 'https://docs.python.org/3/tutorial/modules.html'}
                    ],
                    'exercises': [
                        'Write a function that accepts variable frequency arguments (*args) and returns their sum.',
                        'Create a module named `utils.py` with a function for password validation and import it into another script.',
                        'Use a lambda function with `map()` to triple every number in a list.'
                    ],
                    'interview_questions': [
                        'What are *args and **kwargs in Python functions?',
                        'What is the difference between a global variable and a local variable?',
                        'How does the Python import system work?'
                    ]
                }
            },
            {
                'title': '5. Object-Oriented Programming (OOP)',
                'description': 'Classes, Objects, Inheritance, Polymorphism, and Encapsulation.',
                'color': '#3776ab',
                'notes': {
                    'explanation': 'OOP is a programming paradigm based on "objects," which can contain data (attributes) and code (methods). The four pillars of OOP are: Encapsulation (hiding data), Inheritance (reusing code), Polymorphism (multiple forms), and Abstraction (hiding complexity).',
                    'example': 'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def speak(self):\n        pass\n\nclass Dog(Animal):\n    def speak(self):\n        return f"{self.name} says Woof!"\n\nmy_dog = Dog("Buddy")\nprint(my_dog.speak())',
                    'video_links': [
                        {'title': 'Python OOP Tutorial (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=ZDa-Z5JzLYM'},
                        {'title': 'Classes and Instances (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=bjLqa4S2_Gg'}
                    ],
                    'reading_links': [
                        {'title': 'Object-Oriented Programming in Python (Real Python)', 'url': 'https://realpython.com/python3-object-oriented-programming/'},
                        {'title': 'Python Classes and Objects (W3Schools)', 'url': 'https://www.w3schools.com/python/python_classes.asp'}
                    ],
                    'exercises': [
                        'Create a `Circle` class with a method to calculate its area.',
                        'Implement a `BankAccount` class with deposit and withdraw methods, ensuring the balance never goes below zero.',
                        'Create a base class `Vehicle` and subclasses `Car` and `Bike` that override a `move()` method.'
                    ],
                    'interview_questions': [
                        'What is the purpose of the `self` parameter?',
                        'What is the difference between a class method and a static method?',
                        'How does inheritance work in Python? (Multiple inheritance and MRO)'
                    ]
                }
            },
            {
                'title': '6. Advanced Topics',
                'description': 'Decorators, Generators, Iterators, and File Handling.',
                'color': '#ffd343',
                'notes': {
                    'explanation': 'Advanced Python features like Decorators (modifying functions), Generators (efficient iterators using "yield"), and Context Managers (safe resource handling via "with") make your code more efficient and Pythonic.',
                    'example': '# Decorator\ndef my_decorator(func):\n    def wrapper():\n        print("Something before.")\n        func()\n        print("Something after.")\n    return wrapper\n\n# Generator\ndef count_up_to(n):\n    count = 1\n    while count <= n:\n        yield count\n        count += 1\n\n# File Handling\nwith open("test.txt", "w") as f:\n    f.write("Hello World")',
                    'video_links': [
                        {'title': 'Decorators: Dynamically Alter Functionality (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=FsAPt_9Bf3U'},
                        {'title': 'Generators: How to use them and why (Corey Schafer)', 'url': 'https://www.youtube.com/watch?v=bD05uGoHi6Q'}
                    ],
                    'reading_links': [
                        {'title': 'Primer on Python Decorators', 'url': 'https://realpython.com/primer-on-python-decorators/'},
                        {'title': 'Python Generators 101', 'url': 'https://realpython.com/introduction-to-python-generators/'}
                    ],
                    'exercises': [
                        'Write a decorator that prints the time taken by a function to execute.',
                        'Create a generator that yields the Fibonacci sequence up to a certain number.',
                        'Read a text file and count the number of occurrences of a specific word.'
                    ],
                    'interview_questions': [
                        'What is a decorator and how is it used?',
                        'How do generators help with memory management?',
                        'What is the difference between an Iterator and an Iterable?'
                    ]
                }
            }
        ]
    },
    'javascript': {
        'title': 'JavaScript Fullstack',
        'steps': [
            {
                'title': '1. JS Fundamentals',
                'description': 'Variables (let, const), data types, operators, and basic logic.',
                'color': '#f7df1e',
                'notes': {
                    'explanation': 'JavaScript is the language of the web. It is high-level, interpreted, and supports multiple paradigms. Fundamentals include declaring variables with `let` and `const`, understanding primitives (String, Number, Boolean, Null, Undefined), and mastering basic operators and conditional logic.',
                    'example': '// Variables and Data Types\nlet score = 90;          // Mutable\nconst playerName = "Dev"; // Immutable\n\n// Basic Logic\nif (score > 50) {\n    console.log("Passed!");\n} else {\n    console.log("Try again.");\n}\n\n// Functions\nfunction sum(a, b) {\n    return a + b;\n}',
                    'video_links': [
                        {'title': 'JavaScript Tutorial for Beginners (Programming with Mosh)', 'url': 'https://www.youtube.com/watch?v=W6NZ1pN839w'},
                        {'title': 'JS Variable & Scopes (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=sjyJBL5fkp8'}
                    ],
                    'reading_links': [
                        {'title': 'JavaScript Guide (MDN)', 'url': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide'},
                        {'title': 'W3Schools JS Tutorial', 'url': 'https://www.w3schools.com/js/'}
                    ],
                    'exercises': [
                        'Create variables for your name, age, and a boolean for "student status", and log them to the console.',
                        'Write a script that takes two numbers and logs their average.',
                        'Write a conditional that checks if a string is longer than 10 characters.'
                    ],
                    'interview_questions': [
                        'What is the difference between `let`, `const`, and `var`?',
                        'How does the `strict equality` (===) differ from `abstract equality` (==)?',
                        'What is hoisting in JavaScript?'
                    ]
                }
            },
            {
                'title': '2. DOM Manipulation',
                'description': 'Selecting elements, event listeners (click, change), and dynamic HTML updates.',
                'color': '#323330',
                'notes': {
                    'explanation': 'The Document Object Model (DOM) is an interface that allows JavaScript to interact with HTML. You can select elements using `querySelector`, change their content with `innerText` or `innerHTML`, and listen for user interactions like clicks using `addEventListener`.',
                    'example': '// Selecting Elements\nconst button = document.querySelector("#myBtn");\nconst title = document.querySelector("h1");\n\n// Event Listener\nbutton.addEventListener("click", () => {\n    title.innerText = "Button Clicked!";\n    title.style.color = "red";\n});',
                    'video_links': [
                        {'title': 'DOM Manipulation Crash Course (Traversy Media)', 'url': 'https://www.youtube.com/watch?v=0ik6X4DJKCc'},
                        {'title': 'JavaScript DOM (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=y17RuWkWdn8'}
                    ],
                    'reading_links': [
                        {'title': 'Introduction to the DOM (MDN)', 'url': 'https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction'},
                        {'title': 'JavaScript DOM Selectors (W3Schools)', 'url': 'https://www.w3schools.com/js/js_htmldom_elements.asp'}
                    ],
                    'exercises': [
                        'Create an HTML button that, when clicked, changes the background color of the page.',
                        'Write a script that selects all paragraphs on a page and adds a class to them.',
                        'Build a simple form where the input text is mirrored in a separate div as you type.'
                    ],
                    'interview_questions': [
                        'What is the difference between `innerText` and `textContent`?',
                        'How do you select an element by its ID vs its Class?',
                        'What is event delegation and why is it useful?'
                    ]
                }
            },
            {
                'title': '3. ES6+ Features',
                'description': 'Arrow functions, Destructuring, Template Literals, and Spread/Rest operators.',
                'color': '#f7df1e',
                'notes': {
                    'explanation': 'ES6 (ECMAScript 2015) and subsequent updates introduced modern syntax that makes JavaScript more concise and powerful. Key features include arrow functions for shorter syntax, destructuring for extracting data from objects/arrays, and template literals for easier string interpolation.',
                    'example': '// Arrow Function & Template Literal\nconst greet = (name) => `Hello, ${name}!`;\n\n// Destructuring\nconst user = { id: 1, email: "test@test.com" };\nconst { email } = user;\n\n// Spread Operator\nconst arr1 = [1, 2];\nconst arr2 = [...arr1, 3, 4]; // [1, 2, 3, 4]',
                    'video_links': [
                        {'title': 'ES6 JavaScript Features (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=nZ1D_GTHK98'},
                        {'title': 'Destructuring (JavaScript.info)', 'url': 'https://www.youtube.com/watch?v=NIqHuW88yKM'}
                    ],
                    'reading_links': [
                        {'title': 'ES6 Guide (MDN)', 'url': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions'},
                        {'title': 'Wes Bos ES6 Course', 'url': 'https://es6.io/'}
                    ],
                    'exercises': [
                        'Convert a standard function to an arrow function.',
                        'Use destructuring to swap two variables.',
                        'Merge two objects into one using the spread operator.'
                    ],
                    'interview_questions': [
                        'What is the difference between an arrow function and a regular function?',
                        'What is the purpose of the rest parameter?',
                        'How does destructuring improve code readability?'
                    ]
                }
            },
            {
                'title': '4. Asynchronous JS',
                'description': 'Callbacks, Promises, and async/await for handling API requests.',
                'color': '#323330',
                'notes': {
                    'explanation': 'Asynchronous programming allows JavaScript to perform long-running tasks like fetching data from a server without blocking the main execution thread. Modern JS uses Promises and the `async/await` syntax to handle these operations cleanly.',
                    'example': '// Async/Await with Fetch\nasync function fetchData() {\n    try {\n        const response = await fetch("https://api.example.com/data");\n        const data = await response.json();\n        console.log(data);\n    } catch (error) {\n        console.error("Error fetching data:", error);\n    }\n}',
                    'video_links': [
                        {'title': 'Async/Await Tutorial (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=V_Kr9OSfDeU'},
                        {'title': 'Promises in JavaScript (Traversy Media)', 'url': 'https://www.youtube.com/watch?v=DHvZLI7Db8E'}
                    ],
                    'reading_links': [
                        {'title': 'Asynchronous JavaScript (MDN)', 'url': 'https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous'},
                        {'title': 'Understanding Promises', 'url': 'https://javascript.info/promise-basics'}
                    ],
                    'exercises': [
                        'Create a function that returns a Promise which resolves with "Success" after 3 seconds.',
                        'Fetch a list of users from `https://jsonplaceholder.typicode.com/users` and log their names.',
                        'Rewrite a callback-based function to use Promises.'
                    ],
                    'interview_questions': [
                        'What is the Event Loop in JavaScript?',
                        'Explain the difference between `Promise.all()` and `Promise.race()`.',
                        'What does `await` actually do to the execution of a function?'
                    ]
                }
            },
            {
                'title': '5. Node.js & Express',
                'description': 'Server-side JavaScript, building REST APIs, and middleware.',
                'color': '#f7df1e',
                'notes': {
                    'explanation': 'Node.js allows you to run JavaScript on the server. Express is a minimal and flexible web application framework for Node.js that provides a robust set of features for web and mobile applications, specifically for building RESTful APIs.',
                    'example': 'const express = require("express");\nconst app = express();\n\napp.get("/", (req, res) => {\n    res.send("Hello World!");\n});\n\napp.listen(3000, () => {\n    console.log("Server is running on port 3000");\n});',
                    'video_links': [
                        {'title': 'Express JS Crash Course (Traversy Media)', 'url': 'https://www.youtube.com/watch?v=L72fhGm1tfE'},
                        {'title': 'Node.js Tutorial for Beginners (Programming with Mosh)', 'url': 'https://www.youtube.com/watch?v=TlB_eWDSMt4'}
                    ],
                    'reading_links': [
                        {'title': 'Express.js Official Docs', 'url': 'https://expressjs.com/'},
                        {'title': 'Introduction to Node.js', 'url': 'https://nodejs.dev/en/learn/'}
                    ],
                    'exercises': [
                        'Initialize a Node.js project using `npm init`.',
                        'Create an Express server with a route that returns a custom JSON object.',
                        'Add a middleware that logs the timestamp of every incoming request.'
                    ],
                    'interview_questions': [
                        'What is the difference between `require` and `import`?',
                        'What is middleware in Express.js?',
                        'Why is Node.js called single-threaded?'
                    ]
                }
            }
        ]
    },
    'react': {
        'title': 'React Specialist',
        'steps': [
            {
                'title': '1. React Basics',
                'description': 'JSX, Components (Functional vs Class), and Props.',
                'color': '#61dafb',
                'notes': {
                    'explanation': 'React is a library for building user interfaces. It uses a component-based architecture where you build small, reusable pieces of UI. JSX is a syntax extension that looks like HTML but lives in JavaScript. Components can receive data passed down from parents via "Props".',
                    'example': 'function Greeting(props) {\n    return <h1>Hello, {props.name}!</h1>;\n}\n\nfunction App() {\n    return <Greeting name="Student" />;\n}',
                    'video_links': [
                        {'title': 'ReactJS Tutorial for Beginners (Codevolution)', 'url': 'https://www.youtube.com/watch?v=QFaFIcGhPoM'},
                        {'title': 'What is React? (SuperSimpleDev)', 'url': 'https://www.youtube.com/watch?v=LMagNcngvcU'}
                    ],
                    'reading_links': [
                        {'title': 'Getting Started with React', 'url': 'https://react.dev/learn'},
                        {'title': 'Components and Props', 'url': 'https://react.dev/learn/passing-props-to-a-component'}
                    ],
                    'exercises': [
                        'Create a `Profile` component that displays a name, age, and bio passed as props.',
                        'Build a simple list of items using `.map()` inside a React component.',
                        'Create a component that changes its text based on a prop value.'
                    ],
                    'interview_questions': [
                        'What is the Virtual DOM and how does it work?',
                        'What is the difference between Functional and Class components?',
                        'Why do we need to import React (in older versions)?'
                    ]
                }
            },
            {
                'title': '2. Hooks',
                'description': 'useState, useEffect, useRef, and Custom Hooks.',
                'color': '#282c34',
                'notes': {
                    'explanation': 'Hooks allow functional components to "hook into" React state and lifecycle features. `useState` manages local state, and `useEffect` handles side effects like data fetching or manual DOM updates. Custom hooks let you reuse stateful logic across components.',
                    'example': 'import { useState, useEffect } from "react";\n\nfunction Counter() {\n    const [count, setCount] = useState(0);\n\n    useEffect(() => {\n        document.title = `Count: ${count}`;\n    }, [count]);\n\n    return (\n        <button onClick={() => setCount(count + 1)}>\n            Count: {count}\n        </button>\n    );\n}',
                    'video_links': [
                        {'title': 'React Hooks Explained (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=O6P86uwfdFE'},
                        {'title': 'useState and useEffect (Codevolution)', 'url': 'https://www.youtube.com/watch?v=f687hBjw0Pz'}
                    ],
                    'reading_links': [
                        {'title': 'Introducing Hooks', 'url': 'https://react.dev/reference/react'},
                        {'title': 'Rules of Hooks', 'url': 'https://react.dev/warnings/invalid-hook-call-warning'}
                    ],
                    'exercises': [
                        'Create a counter with an increment, decrement, and reset button.',
                        'Build a component that fetches data from an API when it mounts using `useEffect`.',
                        'Create a toggle switch using `useState`.'
                    ],
                    'interview_questions': [
                        'What are the rules of Hooks?',
                        'What is the difference between `useEffect` and `useLayoutEffect`?',
                        'When should you use `useMemo` or `useCallback`?'
                    ]
                }
            },
            {
                'title': '3. State Management',
                'description': 'Context API, Redux Toolkit, or Zustand.',
                'color': '#61dafb',
                'notes': {
                    'explanation': 'In complex applications, passing props through many layers (Prop Drilling) becomes difficult. State management tools like the Context API (built-in) or Redux Toolkit (external) allow you to share state globally across the entire app.',
                    'example': '// Context API\nconst MyContext = React.createContext();\n\nfunction App() {\n    return (\n        <MyContext.Provider value="Hello World">\n            <Child />\n        </MyContext.Provider>\n    );\n}\n\nfunction Child() {\n    const value = React.useContext(MyContext);\n    return <div>{value}</div>;\n}',
                    'video_links': [
                        {'title': 'React Context API (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=5LrDIWkK_Bc'},
                        {'title': 'Redux Toolkit Crash Course (Dave Gray)', 'url': 'https://www.youtube.com/watch?v=938f3Ynd7jU'}
                    ],
                    'reading_links': [
                        {'title': 'Passing Data Deeply with Context', 'url': 'https://react.dev/learn/passing-data-deeply-with-context'},
                        {'title': 'Redux Toolkit Quick Start', 'url': 'https://redux-toolkit.js.org/tutorials/quick-start'}
                    ],
                    'exercises': [
                        'Convert a prop-drilling example into one that uses the Context API.',
                        'Build a simple shopping cart state using Redux Toolkit.',
                        'Use `useReducer` to manage state for a complex form.'
                    ],
                    'interview_questions': [
                        'What is Prop Drilling and how do you solve it?',
                        'When should you use Context API vs Redux?',
                        'What are actions, reducers, and the store in Redux?'
                    ]
                }
            },
            {
                'title': '4. Routing',
                'description': 'React Router DOM for single-page application navigation.',
                'color': '#282c34',
                'notes': {
                    'explanation': 'React Router is the standard library for routing in React. It enables the navigation among views of various components in a React application, allows changing the browser URL, and keeps the UI in sync with the URL.',
                    'example': 'import { BrowserRouter, Routes, Route, Link } from "react-router-dom";\n\nfunction App() {\n    return (\n        <BrowserRouter>\n            <nav><Link to="/">Home</Link></nav>\n            <Routes>\n                <Route path="/" element={<Home />} />\n                <Route path="/about" element={<About />} />\n            </Routes>\n        </BrowserRouter>\n    );\n}',
                    'video_links': [
                        {'title': 'React Router v6 Tutorial (Web Dev Simplified)', 'url': 'https://www.youtube.com/watch?v=Ul3y1LXxzdU'},
                        {'title': 'React Router Docs Guide', 'url': 'https://www.youtube.com/watch?v=Ul3y1LXxzdU'}
                    ],
                    'reading_links': [
                        {'title': 'React Router Official Documentation', 'url': 'https://reactrouter.com/en/main'},
                        {'title': 'W3Schools React Router', 'url': 'https://www.w3schools.com/react/react_router.asp'}
                    ],
                    'exercises': [
                        'Create a multiview app with a Home, Services, and Contact page.',
                        'Use `useParams` to create a dynamic route like `/user/:id`.',
                        'Implement a Protected Route that only allows logged-in users to access it.'
                    ],
                    'interview_questions': [
                        'What is the difference between `Link` and `<a>` tag in React Router?',
                        'How do you handle 404 pages in React Router?',
                        'What is the purpose of the `Outlet` component?'
                    ]
                }
            },
            {
                'title': '5. Next.js',
                'description': 'Server-Side Rendering (SSR), Static Site Generation (SSG), and API routes.',
                'color': '#61dafb',
                'notes': {
                    'explanation': 'Next.js is a React framework that enables features such as server-side rendering and generating static websites for React based web applications. It provides features like file-based routing, automatic code splitting, and optimized image handling.',
                    'example': '// Next.js App Router Page\nexport default function Page() {\n    return <h1>Built with Next.js!</h1>\n}\n\n// API Route\nexport async function GET() {\n    return Response.json({ message: "Hello from the server!" })\n}',
                    'video_links': [
                        {'title': 'Next.js 14 Complete Course (JavaScript Mastery)', 'url': 'https://www.youtube.com/watch?v=wm5gMKuwSYk'},
                        {'title': 'Next.js in 100 Seconds (Fireship)', 'url': 'https://www.youtube.com/watch?v=Sklc_fQBmcs'}
                    ],
                    'reading_links': [
                        {'title': 'Next.js Documentation', 'url': 'https://nextjs.org/docs'},
                        {'title': 'Next.js vs React: What is the difference?', 'url': 'https://vercel.com/blog/nextjs-vs-react'}
                    ],
                    'exercises': [
                        'Initialize a new Next.js app using `npx create-next-app`.',
                        'Create a dynamic route for a blog post: `/blog/[slug]`.',
                        'Use `fetch` within a Server Component to display data from an external API.'
                    ],
                    'interview_questions': [
                        'What is the difference between Server Components and Client Components?',
                        'Explain SSR vs SSG vs ISR.',
                        'What is the purpose of the `_app.js` and `_document.js` files in the Pages Router?'
                    ]
                }
            }
        ]
    },
    'datascience': {
        'title': 'Data Scientist',
        'steps': [
            {
                'title': '1. Python for Data Science',
                'description': 'NumPy for numerical computing and Pandas for data manipulation.',
                'color': '#ef4444',
                'notes': {
                    'explanation': 'Python is the leading language for data science. NumPy provides support for large, multi-dimensional arrays and matrices, along with a collection of mathematical functions. Pandas is built on top of NumPy and provides the DataFrame object, which is essential for data manipulation and analysis.',
                    'example': 'import pandas as pd\nimport numpy as np\n\n# NumPy Array\narr = np.array([1, 2, 3])\n\n# Pandas DataFrame\ndata = {"Name": ["Alice", "Bob"], "Age": [25, 30]}\ndf = pd.DataFrame(data)\nprint(df.head())',
                    'video_links': [
                        {'title': 'Pandas Tutorial (Keith Galli)', 'url': 'https://www.youtube.com/watch?v=vmEHCJofslg'},
                        {'title': 'NumPy Crash Course (Python Engineer)', 'url': 'https://www.youtube.com/watch?v=QUT1VHiLmmI'}
                    ],
                    'reading_links': [
                        {'title': 'Pandas Getting Started', 'url': 'https://pandas.pydata.org/docs/getting_started/index.html'},
                        {'title': 'NumPy Quickstart', 'url': 'https://numpy.org/doc/stable/user/quickstart.html'}
                    ],
                    'exercises': [
                        'Create a NumPy array of 10 zeros and then replace the 5th element with 1.',
                        'Load a sample CSV file using Pandas and print the first 10 rows.',
                        'Filter a DataFrame to show only rows where a specific column value is greater than 50.'
                    ],
                    'interview_questions': [
                        'What is the difference between a NumPy array and a Python list?',
                        'How do you handle missing values (NaN) in a Pandas DataFrame?',
                        'Explain the difference between `loc` and `iloc` in Pandas.'
                    ]
                }
            },
            {
                'title': '2. Data Visualization',
                'description': 'Matplotlib and Seaborn for plotting graphs and insights.',
                'color': '#111827',
                'notes': {
                    'explanation': 'Data visualization is the graphical representation of information and data. By using visual elements like charts, graphs, and maps, data visualization tools provide an accessible way to see and understand trends, outliers, and patterns in data.',
                    'example': 'import matplotlib.pyplot as plt\nimport seaborn as sns\n\n# Simple Plot\nplt.plot([1, 2, 3], [4, 5, 6])\nplt.title("Sample Plot")\nplt.show()\n\n# Seaborn Boxplot\nsns.boxplot(x="day", y="total_bill", data=tips)',
                    'video_links': [
                        {'title': 'Matplotlib Tutorial (Keith Galli)', 'url': 'https://www.youtube.com/watch?v=0P7QnIQDBJY'},
                        {'title': 'Seaborn Data Visualization (Data School)', 'url': 'https://www.youtube.com/watch?v=6GUZp7k6Uzo'}
                    ],
                    'reading_links': [
                        {'title': 'Matplotlib Tutorials', 'url': 'https://matplotlib.org/stable/tutorials/index.html'},
                        {'title': 'Seaborn Introduction', 'url': 'https://seaborn.pydata.org/tutorial/introduction.html'}
                    ],
                    'exercises': [
                        'Create a line plot showing the growth of a variable over time.',
                        'Use Seaborn to create a heatmap showing the correlation between different columns in a dataset.',
                        'Build a bar chart comparing the sales of different products.'
                    ],
                    'interview_questions': [
                        'When would you use a scatter plot vs a line plot?',
                        'What is the purpose of a Box Plot?',
                        'How do you customize the labels and legends in a Matplotlib figure?'
                    ]
                }
            },
            {
                'title': '3. Exploratory Data Analysis (EDA)',
                'description': 'Cleaning data, handling missing values, and statistical summary.',
                'color': '#ef4444',
                'notes': {
                    'explanation': 'EDA is an approach to analyzing datasets to summarize their main characteristics, often with visual methods. It is the most important step in any data science project as it helps you understand the data, find patterns, and detect anomalies or outliers before modeling.',
                    'example': 'import pandas as pd\ndf = pd.read_csv("data.csv")\n\n# Quick Stats\nprint(df.describe())\n\n# Missing Values\nprint(df.isnull().sum())\n\n# Filling Missing Values\ndf["Age"] = df["Age"].fillna(df["Age"].mean())',
                    'video_links': [
                        {'title': 'Exploratory Data Analysis (Krish Naik)', 'url': 'https://www.youtube.com/watch?v=-o3AxdVcUtQ'},
                        {'title': 'EDA with Python (Ken Jee)', 'url': 'https://www.youtube.com/watch?v=xi0vhXFPegw'}
                    ],
                    'reading_links': [
                        {'title': 'Comprehensive Guide to EDA', 'url': 'https://towardsdatascience.com/exploratory-data-analysis-8fc1943d0354'},
                        {'title': 'Pandas Profiling for EDA', 'url': 'https://github.com/ydataai/ydata-profiling'}
                    ],
                    'exercises': [
                        'Load a dataset and perform a univariate analysis of all numerical columns.',
                        'Detect and handle outliers in a dataset using the Interquartile Range (IQR) method.',
                        'Create a correlation matrix and visualize it using a Seaborn heatmap.'
                    ],
                    'interview_questions': [
                        'Why is EDA critical before training an ML model?',
                        'How do you handle categorical variables in a dataset?',
                        'What is the difference between data cleaning and data transformation?'
                    ]
                }
            },
            {
                'title': '4. Machine Learning Basics',
                'description': 'Scikit-learn: Linear Regression, Logistic Regression, Decision Trees.',
                'color': '#111827',
                'notes': {
                    'explanation': 'Machine Learning is a field of AI that uses algorithms to parse data, learn from it, and then make a determination or prediction about something in the world. Key concepts include Supervised Learning (Linear Regression, KNN), Unsupervised Learning (K-Means), and Reinforcement Learning.',
                    'example': 'from sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\n\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\n\npredictions = model.predict(X_test)',
                    'video_links': [
                        {'title': 'Machine Learning Tutorial (Sentdex)', 'url': 'https://www.youtube.com/watch?v=OGxgnH8y2NM'},
                        {'title': 'StatQuest: Machine Learning (Josh Starmer)', 'url': 'https://www.youtube.com/watch?v=Gv9_4yM8TXE'}
                    ],
                    'reading_links': [
                        {'title': 'Scikit-learn User Guide', 'url': 'https://scikit-learn.org/stable/user_guide.html'},
                        {'title': 'ML Mastery by Jason Brownlee', 'url': 'https://machinelearningmastery.com/'}
                    ],
                    'exercises': [
                        'Train a Logistic Regression model to classify iris flower species.',
                        'Compare the performance of a Decision Tree vs a Random Forest on a small dataset.',
                        'Implement K-Means clustering on a dataset with multiple features.'
                    ],
                    'interview_questions': [
                        'Explain the Bias-Variance tradeoff.',
                        'What is Cross-Validation and why is it used?',
                        'What are Precision, Recall, and F1-score?'
                    ]
                }
            },
            {
                'title': '5. Deep Learning',
                'description': 'Intro to Neural Networks, TensorFlow, or PyTorch.',
                'color': '#ef4444',
                'notes': {
                    'explanation': 'Deep Learning is a subset of machine learning based on artificial neural networks with multiple layers (hence "deep"). It mimics the structure and function of the human brain to solve complex problems in computer vision, natural language processing, and more.',
                    'example': 'import tensorflow as tf\nfrom tensorflow.keras import layers\n\nmodel = tf.keras.Sequential([\n    layers.Dense(64, activation="relu", input_shape=(784,)),\n    layers.Dense(10, activation="softmax")\n])\n\nmodel.compile(optimizer="adam", loss="categorical_crossentropy")\nmodel.fit(x_train, y_train, epochs=5)',
                    'video_links': [
                        {'title': 'Neural Networks in 10 Minutes (3Blue1Brown)', 'url': 'https://www.youtube.com/watch?v=aircAruvnKk'},
                        {'title': 'Deep Learning Specialization (Andrew Ng)', 'url': 'https://www.youtube.com/playlist?list=PLpnmP06VthvcIqI6_J06KkIDeX8W6p_A4'}
                    ],
                    'reading_links': [
                        {'title': 'Neural Networks and Deep Learning (Free Book)', 'url': 'http://neuralnetworksanddeeplearning.com/'},
                        {'title': 'TensorFlow Tutorials', 'url': 'https://www.tensorflow.org/tutorials'}
                    ],
                    'exercises': [
                        'Build a simple neural net with 1 hidden layer to solve the XOR problem.',
                        'Train a Convolutional Neural Network (CNN) to classify images from the CIFAR-10 dataset.',
                        'Use a pre-trained Recurrent Neural Network (RNN) for text generation.'
                    ],
                    'interview_questions': [
                        'What is a Neural Network and what are its components?',
                        'Why do we use Activation Functions? Give examples.',
                        'What is the difference between Gradient Descent and Stochastic Gradient Descent (SGD)?'
                    ]
                }
            }
        ]
    },
    'dataanalytics': {
        'title': 'Data Analytics',
        'steps': [
            {
                'title': '1. Data Cleaning',
                'description': 'Handling missing values, duplicates, and data type conversions using Excel or Python.',
                'color': '#2196f3',
                'notes': {
                    'explanation': 'Data cleaning is the process of fixing or removing incorrect, corrupted, incorrectly formatted, duplicate, or incomplete data within a dataset. It is the foundation of any reliable analysis.',
                    'example': '# Python (Pandas) Data Cleaning\ndf.drop_duplicates(inplace=True)\ndf.fillna(df.mean(), inplace=True)\ndf["date"] = pd.to_datetime(df["date"])',
                    'video_links': [
                        {'title': 'Data Cleaning Tutorial (Alex The Analyst)', 'url': 'https://www.youtube.com/watch?v=bDhvCp4gzjI'},
                        {'title': 'Clean Data with Python (Ken Jee)', 'url': 'https://www.youtube.com/watch?v=XI5Gv6L9iBc'}
                    ],
                    'reading_links': [
                        {'title': 'The Ultimate Guide to Data Cleaning', 'url': 'https://www.tableau.com/learn/articles/what-is-data-cleaning'},
                        {'title': 'Pandas Data Cleaning Guide', 'url': 'https://realpython.com/python-data-cleaning-numpy-pandas/'}
                    ],
                    'exercises': [
                        'Take a messy CSV file and remove all rows with more than 2 null values.',
                        'Convert a column of currency strings (e.g., "$100") to numeric floats.',
                        'Identify and remove outliers from a "Price" column using the IQR method.'
                    ],
                    'interview_questions': [
                        'What is the difference between data cleaning and data wrangling?',
                        'How do you handle missing data in a skewed distribution?',
                        'What are the common signs of "dirty" data?'
                    ]
                }
            },
            {
                'title': '2. Statistical Analysis',
                'description': 'Mean, Median, Mode, Standard Deviation, and Correlation.',
                'color': '#ff9800',
                'notes': {
                    'explanation': 'Statistics provides the tools to summarize data and find relationships between variables. Descriptive statistics describe the features of a dataset, while inferential statistics help us make conclusions about a larger population.',
                    'example': '# Descriptive Stats in Python\nprint(df.describe())\nprint(f"Correlation: {df[\'sales\'].corr(df[\'ad_spend\'])}")',
                    'video_links': [
                        {'title': 'Statistics for Data Science (Khan Academy)', 'url': 'https://www.youtube.com/watch?v=VoroD0L-U9s'},
                        {'title': 'Statistics Crash Course (FreeCodeCamp)', 'url': 'https://www.youtube.com/watch?v=xxpc-HPKN28'}
                    ],
                    'reading_links': [
                        {'title': 'Intro to Statistics (StatQuest)', 'url': 'https://statquest.org/'},
                        {'title': 'Statistics for Data Analysis (W3Schools)', 'url': 'https://www.w3schools.com/statistics/'}
                    ],
                    'exercises': [
                        'Calculate the mean, median, and mode for a dataset of exam scores.',
                        'Find the standard deviation of temperatures over a week to measure variability.',
                        'Perform a T-test to see if there is a significant difference between two marketing campaigns.'
                    ],
                    'interview_questions': [
                        'What is the difference between Mean and Median? When should you use which?',
                        'Explain the concept of P-value in simple terms.',
                        'What is the Normal Distribution and why is it important?'
                    ]
                }
            },
            {
                'title': '3. SQL for Analytics',
                'description': 'Database querying: Joins, Aggregations, Window Functions, and Subqueries.',
                'color': '#4caf50',
                'notes': {
                    'explanation': 'SQL (Structured Query Language) is essential for extracting data from databases. Analysts use SQL to join multiple tables, aggregate numbers (Total Sales by Month), and use Window Functions to calculate running totals or rankings.',
                    'example': '-- SQL Aggregation and Join\nSELECT c.name, SUM(o.amount) as total_spent\nFROM customers c\nJOIN orders o ON c.id = o.customer_id\nGROUP BY c.name\nHAVING SUM(o.amount) > 1000;',
                    'video_links': [
                        {'title': 'SQL for Data Analytics (Alex The Analyst)', 'url': 'https://www.youtube.com/watch?v=7S_tz1z_5bA'},
                        {'title': 'SQL Joins Explained (Maven Analytics)', 'url': 'https://www.youtube.com/watch?v=9yeOJ0Z3pmw'}
                    ],
                    'reading_links': [
                        {'title': 'SQL Tutorial (Mode Analytics)', 'url': 'https://mode.com/sql-tutorial/'},
                        {'title': 'W3Schools SQL Reference', 'url': 'https://www.w3schools.com/sql/'}
                    ],
                    'exercises': [
                        'Write a query to find the top 5 customers by total order volume.',
                        'Use a LEFT JOIN to find all products that have never been ordered.',
                        'Calculate a 7-day rolling average of sales using a Window Function.'
                    ],
                    'interview_questions': [
                        'What is the difference between WHERE and HAVING?',
                        'Explain the difference between Inner, Left, and Full Outer Joins.',
                        'How do you handle NULL values in a SQL calculation?'
                    ]
                }
            },
            {
                'title': '4. Data Visualization & BI',
                'description': 'Dashboards with Tableau, Power BI, or Python Libraries.',
                'color': '#9c27b0',
                'notes': {
                    'explanation': 'Data visualization is about telling a story with data. Business Intelligence (BI) tools like Tableau and Power BI allow you to create interactive dashboards that help stakeholders make decisions quickly.',
                    'example': '# Python Visualization (Plotly)\nimport plotly.express as px\nfig = px.bar(df, x="Category", y="Sales", color="Region")\nfig.show()',
                    'video_links': [
                        {'title': 'Tableau for Beginners (Kevin Stratvert)', 'url': 'https://www.youtube.com/watch?v=jEgVto5QME8'},
                        {'title': 'Power BI Full Course (Edureka)', 'url': 'https://www.youtube.com/watch?v=3u7MQz1Ey8A'}
                    ],
                    'reading_links': [
                        {'title': 'Visual Vocabulary (Financial Times)', 'url': 'https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary'},
                        {'title': 'Storytelling with Data (Cole Knaflic)', 'url': 'https://www.storytellingwithdata.com/'}
                    ],
                    'exercises': [
                        'Create a dual-axis chart comparing Sales and Profit over time.',
                        'Build a dashboard that allows users to filter data by Region and Year.',
                        'Identify the best chart type to show the distribution of employee salaries.'
                    ],
                    'interview_questions': [
                        'Which chart would you use to show a trend over time? Why?',
                        'What is the difference between a Dimension and a Measure in BI tools?',
                        'Describe a time you used data visualization to persuade a stakeholder.'
                    ]
                }
            },
            {
                'title': '5. Insights & Reporting',
                'description': 'Interpreting results, identifying trends, and presenting to stakeholders.',
                'color': '#607d8b',
                'notes': {
                    'explanation': 'The final step of analytics is communication. An analyst must interpret technical findings into business insights. This involves identifying the "Why" behind the data and providing actionable recommendations.',
                    'example': 'Insight: "Sales dropped by 15% in Q3 due to a delay in supply chain."\nAction: "Diversify suppliers to prevent future inventory shortages."',
                    'video_links': [
                        {'title': 'Data Analyst Presentation Skills (Luke Barousse)', 'url': 'https://www.youtube.com/watch?v=mD0e7T7T7-s'},
                        {'title': 'How to Write a Data Report (CareerFoundry)', 'url': 'https://www.youtube.com/watch?v=6Psc2Xm6zM0'}
                    ],
                    'reading_links': [
                        {'title': 'Executive Reporting Best Practices', 'url': 'https://www.klipfolio.com/blog/executive-reporting-best-practices'},
                        {'title': 'Communicating Data Insights', 'url': 'https://hbr.org/2013/04/how-to-tell-a-story-with-data'}
                    ],
                    'exercises': [
                        'Write a one-page executive summary based on the findings of a sales dataset.',
                        'Create a slide deck presenting the ROI of a new software implementation.',
                        'Practice explaining a complex statistical concept (like Correlation) to a non-technical manager.'
                    ],
                    'interview_questions': [
                        'How do you handle a situation where the data contradicts a manager\'s intuition?',
                        'What are the most important metrics (KPIs) for an E-commerce business?',
                        'How do you ensure your reports are accurate and error-free?'
                    ]
                }
            }
        ]
    },
    'java': {
        'title': 'Java Backend',
        'steps': [
            {
                'title': '1. Java Basics',
                'description': 'JVM, variables, data types, and syntax.',
                'color': '#f8981d',
                'notes': {
                    'explanation': 'Java is a class-based, object-oriented programming language designed to have as few implementation dependencies as possible. It runs on the Java Virtual Machine (JVM), enabling "Write Once, Run Anywhere".',
                    'example': 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, World!");\n    }\n}',
                    'video_links': [
                        {'title': 'Java Tutorial for Beginners (Mosh)', 'url': 'https://www.youtube.com/watch?v=eIrMbLywjVk'},
                        {'title': 'Java Full Course (Bro Code)', 'url': 'https://www.youtube.com/watch?v=A74ToWsc-yA'}
                    ],
                    'reading_links': [
                        {'title': 'Java Documentation (Oracle)', 'url': 'https://docs.oracle.com/en/java/'},
                        {'title': 'W3Schools Java Tutorial', 'url': 'https://www.w3schools.com/java/'}
                    ],
                    'exercises': [
                        'Write a program that takes an integer and prints if it is prime.',
                        'Create a calculator that handles basic arithmetic (+, -, *, /).',
                        'Write a script to reverse a string without using built-in methods.'
                    ],
                    'interview_questions': [
                        'What is the JVM, JRE, and JDK?',
                        'Why is Java not a purely object-oriented language?',
                        'What is the difference between `==` and `.equals()`?'
                    ]
                }
            },
            {
                'title': '2. OOP in Java',
                'description': 'Inheritance, Interfaces, and Abstraction.',
                'color': '#5382a1',
                'notes': {
                    'explanation': 'Java is built around the OOP paradigm. It supports single inheritance for classes but multiple inheritance through interfaces. Abstraction is achieved via abstract classes and interfaces.',
                    'example': 'interface Animal {\n    void sound();\n}\n\nclass Dog implements Animal {\n    public void sound() { System.out.println("Bark"); }\n}',
                    'video_links': [
                        {'title': 'Java OOPs Concepts (Telusko)', 'url': 'https://www.youtube.com/watch?v=bSrm9RxwBaQ'},
                        {'title': 'Java Interfaces (Programming with Mosh)', 'url': 'https://www.youtube.com/watch?v=vVjHh4qV6pE'}
                    ],
                    'reading_links': [
                        {'title': 'Object-Oriented Programming in Java', 'url': 'https://www.geeksforgeeks.org/object-oriented-programming-oops-concept-in-java/'},
                        {'title': 'Interfaces and Inheritance (Oracle)', 'url': 'https://docs.oracle.com/javase/tutorial/java/IandI/index.html'}
                    ],
                    'exercises': [
                        'Build a Library Management System with classes for Book and Member.',
                        'Create an interface `Shape` and implement it in `Circle` and `Square`.',
                        'Demonstrate method overloading and overriding in a single program.'
                    ],
                    'interview_questions': [
                        'What is the difference between an Abstract Class and an Interface?',
                        'Can we override a static method in Java?',
                        'What is the purpose of the `super` keyword?'
                    ]
                }
            },
            {
                'title': '3. Java Collections',
                'description': 'ArrayList, HashMap, and Stream API.',
                'color': '#f8981d',
                'notes': {
                    'explanation': 'The Java Collections Framework provides an architecture to store and manipulate a group of objects. It includes interfaces like List, Set, Map and many implementation classes. Streams (Java 8+) allow for functional-style operations on collections.',
                    'example': 'import java.util.*;\nList<String> list = new ArrayList<>();\nlist.add("Java");\nlist.stream().filter(s -> s.startsWith("J")).forEach(System.out::println);',
                    'video_links': [
                        {'title': 'Java Collections Framework (Telusko)', 'url': 'https://www.youtube.com/watch?v=NWS1p42845k'},
                        {'title': 'Java Streams API (Amigoscode)', 'url': 'https://www.youtube.com/watch?v=t1-YZ6bF-g0'}
                    ],
                    'reading_links': [
                        {'title': 'Collections Framework (Oracle)', 'url': 'https://docs.oracle.com/javase/8/docs/technotes/guides/collections/overview.html'},
                        {'title': 'Java 8 Stream Tutorial', 'url': 'https://winterbe.com/posts/2014/03/16/java-8-streams-tutorial/'}
                    ],
                    'exercises': [
                        'Sort a list of objects based on a specific attribute using a Comparator.',
                        'Use a HashMap to count the frequency of words in a paragraph.',
                        'Find the first three even numbers in a list using Streams.'
                    ],
                    'interview_questions': [
                        'Difference between ArrayList and LinkedList.',
                        'How does a HashMap work internally?',
                        'What is the difference between `fail-fast` and `fail-safe` iterators?'
                    ]
                }
            },
            {
                'title': '4. Multithreading',
                'description': 'Threads, Runnable, and Synchronization.',
                'color': '#5382a1',
                'notes': {
                    'explanation': 'Multithreading in Java is a process of executing multiple threads simultaneously. A thread is a lightweight sub-process. It is used to perform multiple tasks at the same time to increase CPU utilization.',
                    'example': 'class MyThread extends Thread {\n    public void run() { System.out.println("Thread running"); }\n}\n// Start thread\nnew MyThread().start();',
                    'video_links': [
                        {'title': 'Java Multithreading Tutorial (Telusko)', 'url': 'https://www.youtube.com/watch?v=Xj1uYKa8SZE'},
                        {'title': 'Concurrency in Java (Defog Tech)', 'url': 'https://www.youtube.com/watch?v=WH5m_SshzVw'}
                    ],
                    'reading_links': [
                        {'title': 'Concurrency in Java (Oracle Docs)', 'url': 'https://docs.oracle.com/javase/tutorial/essential/concurrency/'},
                        {'title': 'Java Multithreading Guide (GeeksforGeeks)', 'url': 'https://www.geeksforgeeks.org/multithreading-in-java/'}
                    ],
                    'exercises': [
                        'Create two threads: one for printing even numbers and one for odd numbers.',
                        'Implement the Producer-Consumer problem using `wait()` and `notify()`.',
                        'Build a simple multi-threaded server that can handle multiple clients.'
                    ],
                    'interview_questions': [
                        'What is the difference between `start()` and `run()` methods?',
                        'What is thread synchronization and why is it needed?',
                        'What is a Deadlock and how can it be avoided?'
                    ]
                }
            },
            {
                'title': '5. Spring Boot',
                'description': 'Building RESTful APIs and Dependency Injection.',
                'color': '#f8981d',
                'notes': {
                    'explanation': 'Spring Boot makes it easy to create stand-alone, production-grade Spring-based Applications. It follows the "Convention over Configuration" principle and provides embedded servers like Tomcat.',
                    'example': '@RestController\npublic class HelloController {\n    @GetMapping("/")\n    public String index() { return "Hello from Spring Boot!"; }\n}',
                    'video_links': [
                        {'title': 'Spring Boot Tutorial for Beginners (Amigoscode)', 'url': 'https://www.youtube.com/watch?v=9SGDpanrc8U'},
                        {'title': 'Spring Boot Crash Course (Dave Gray)', 'url': 'https://www.youtube.com/watch?v=XUe6S_Kiz-E'}
                    ],
                    'reading_links': [
                        {'title': 'Spring Boot Official Documentation', 'url': 'https://spring.io/projects/spring-boot'},
                        {'title': 'Building a RESTful Web Service (Spring)', 'url': 'https://spring.io/guides/gs/rest-service/'}
                    ],
                    'exercises': [
                        'Create a "Hello World" REST API using Spring Initializr.',
                        'Build a CRUD application for managing a list of "Tasks".',
                        'Add validation and error handling to your Spring Boot controllers.'
                    ],
                    'interview_questions': [
                        'What is Dependency Injection (DI) and how is it used in Spring?',
                        'Explain the purpose of `@SpringBootApplication`.',
                        'Difference between `@RestController` and `@Controller`.'
                    ]
                }
            }
        ]
    },
    'excel': {
        'title': 'Excel Specialist',
        'steps': [
            {
                'title': '1. Basic Formulas & Formatting',
                'description': 'SUM, AVERAGE, formatting cells, and basic cleanup.',
                'color': '#217346',
                'notes': {
                    'explanation': 'Excel is the most widely used tool for data analysis. Basics include mastering mathematical operators, understanding relative vs absolute cell references ($A$1), and formatting data for readability.',
                    'example': '=SUM(A1:A10)\n=AVERAGE(B1:B10)\n=A1*1.05 (Increase by 5%)',
                    'video_links': [
                        {'title': 'Excel for Beginners (Kevin Stratvert)', 'url': 'https://www.youtube.com/watch?v=KbW306G_Hk0'},
                        {'title': 'Top 10 Excel Formulas (Leila Gharani)', 'url': 'https://www.youtube.com/watch?v=fS_6UAsS8v0'}
                    ],
                    'reading_links': [
                        {'title': 'Excel Basics (Microsoft Support)', 'url': 'https://support.microsoft.com/en-us/excel'},
                        {'title': 'Excel Formula Reference (Exceljet)', 'url': 'https://exceljet.net/formulas'}
                    ],
                    'exercises': [
                        'Calculate the total revenue for a list of products (Quantity * Price).',
                        'Use "Conditional Formatting" to highlight cells with values greater than 50.',
                        'Freeze the top row of a large dataset to keep headers visible.'
                    ],
                    'interview_questions': [
                        'What is a relative cell reference vs an absolute cell reference?',
                        'How do you wrap text in a cell?',
                        'What is the difference between a formula and a function?'
                    ]
                }
            },
            {
                'title': '2. Data Analysis & Pivots',
                'description': 'Pivot Tables, Slicers, and Data Visualization.',
                'color': '#107c10',
                'notes': {
                    'explanation': 'Pivot Tables are Excel\'s most powerful feature for summarizing large datasets. They allow you to group data, calculate totals, and explore patterns without writing complex formulas.',
                    'example': 'Steps: Select Data -> Insert Pivot Table -> Drag "Category" to Rows and "Sales" to Values.',
                    'video_links': [
                        {'title': 'Pivot Tables for Beginners (Leila Gharani)', 'url': 'https://www.youtube.com/watch?v=9NUjwhV_u9A'},
                        {'title': 'Excel Charts & Dashboards (MyOnlineTrainingHub)', 'url': 'https://www.youtube.com/watch?v=Yp69I_P0p8Q'}
                    ],
                    'reading_links': [
                        {'title': 'Pivot Table Guide (Microsoft)', 'url': 'https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-b731-43f1-b1e9-bb33d5LC8a57'},
                        {'title': 'Excel Dashboard Best Practices', 'url': 'https://www.contextures.com/excel-dashboard-best-practices.html'}
                    ],
                    'exercises': [
                        'Create a Pivot Table to show total sales by region and month.',
                        'Add a Slicer to a Pivot Chart to allow interactive filtering.',
                        'Identify the top 3 selling products using a Pivot Table.'
                    ],
                    'interview_questions': [
                        'How do you refresh a Pivot Table when the source data changes?',
                        'What is the purpose of a Slicer?',
                        'Can you create a Pivot Table from multiple data sources?'
                    ]
                }
            },
            {
                'title': '3. Intermediate Functions',
                'description': 'VLOOKUP, XLOOKUP, IF, and nested formulas.',
                'color': '#217346',
                'notes': {
                    'explanation': 'Lookup functions help you connect data between different sheets or tables. `XLOOKUP` is the modern, more powerful replacement for `VLOOKUP` and `HLOOKUP`.',
                    'example': '=XLOOKUP(A2, Products!A:A, Products!B:B, "Not Found")\n=IF(B2>100, "High", "Low")',
                    'video_links': [
                        {'title': 'XLOOKUP vs VLOOKUP (Leila Gharani)', 'url': 'https://www.youtube.com/watch?v=pS68P8Osk2o'},
                        {'title': 'IF Function Mastery (MyOnlineTrainingHub)', 'url': 'https://www.youtube.com/watch?v=Hnd_hP1pTo0'}
                    ],
                    'reading_links': [
                        {'title': 'VLOOKUP Function (Microsoft)', 'url': 'https://support.microsoft.com/en-us/office/vlookup-function-ad96b9ef-9x06-4b0e-982c-7x0f0b4b2b2b'},
                        {'title': 'XLOOKUP Guide (Exceljet)', 'url': 'https://exceljet.net/functions/xlookup-function'}
                    ],
                    'exercises': [
                        'Use XLOOKUP to find an employee\'s department based on their ID.',
                        'Write a nested IF statement to assign grades (A, B, C) based on scores.',
                        'Combine IFERROR with VLOOKUP to show "No Result" instead of an error code.'
                    ],
                    'interview_questions': [
                        'Why is XLOOKUP better than VLOOKUP?',
                        'What is the purpose of the IFERROR function?',
                        'How do you look up a value that is to the left of your lookup column?'
                    ]
                }
            },
            {
                'title': '4. Automation & Power Query',
                'description': 'Cleaning data with Power Query and basic Macros.',
                'color': '#107c10',
                'notes': {
                    'explanation': 'Power Query is a data transformation and preparation engine. It allows you to import data from varied sources and "clean" it through a series of steps that can be refreshed with one click.',
                    'example': 'Data -> Get Data -> From File -> CSV -> Transform Data.',
                    'video_links': [
                        {'title': 'Power Query for Beginners (Leila Gharani)', 'url': 'https://www.youtube.com/watch?v=6lBqS_WszFk'},
                        {'title': 'Intro to Excel Macros (Kevin Stratvert)', 'url': 'https://www.youtube.com/watch?v=q6P41yR3v6I'}
                    ],
                    'reading_links': [
                        {'title': 'What is Power Query? (Microsoft)', 'url': 'https://support.microsoft.com/en-us/office/about-power-query-in-excel-71b49x0e-473d-4c3e-bbc0-b442L8a57'},
                        {'title': 'Excel VBA Guide for Beginners', 'url': 'https://www.excel-easy.com/vba.html'}
                    ],
                    'exercises': [
                        'Import 3 different CSV files and combine them into one table using Power Query.',
                        'Record a simple Macro that applies a specific formatting style to a selected range.',
                        'Create a Power Query step that automatically removes nulls every time data is refreshed.'
                    ],
                    'interview_questions': [
                        'What is the difference between Power Query and VBA?',
                        'How do you record a Macro?',
                        'What is the benefit of using Power Query over manual cleaning?'
                    ]
                }
            }
        ]
    },
    'devops': {
        'title': 'DevOps & Platform Engineering',
        'steps': [
            {
                'title': '1. Linux & Scripting',
                'description': 'Linux file system, permissions, and Bash scripting basics.',
                'color': '#2196f3',
                'notes': {
                    'explanation': 'Linux is the backbone of the internet. A DevOps engineer must be comfortable with the command line (CLI), managing users/permissions (chmod, chown), and automating tasks using Bash scripts.',
                    'example': '#!/bin/bash\n# Simple Backup Script\ntar -cvf backup_$(date +%F).tar /var/www/html\necho "Backup Complete!"',
                    'video_links': [
                        {'title': 'Linux for Beginners (The Linux Foundation)', 'url': 'https://www.youtube.com/watch?v=wBp0Rb-ZJak'},
                        {'title': 'Bash Scripting Full Course (FreeCodeCamp)', 'url': 'https://www.youtube.com/watch?v=e7BufAVwGyM'}
                    ],
                    'reading_links': [
                        {'title': 'Linux Command Line Cheat Sheet', 'url': 'https://linuxjourney.com/'},
                        {'title': 'Advanced Bash Scripting Guide', 'url': 'https://tldp.org/LDP/abs/html/'}
                    ],
                    'exercises': [
                        'Write a script that creates 10 directories named "user_1" to "user_10".',
                        'Find all files in /var/log ending in .log and compress them.',
                        'Change the permissions of a file so only the owner can read/write it.'
                    ],
                    'interview_questions': [
                        'What is the difference between a Hard Link and a Soft Link?',
                        'How do you check for running processes and kill one?',
                        'What does `chmod 755` do?'
                    ]
                }
            },
            {
                'title': '2. Version Control (Git)',
                'description': 'Branching strategies, Merging, and GitHub Actions.',
                'color': '#ff9800',
                'notes': {
                    'explanation': 'Git is essential for collaboration. Beyond basic commits, DevOps focuses on branching strategies (GitFlow) and integrating Git with CI/CD tools via Webhooks and Actions.',
                    'example': 'git checkout -b feature/new-logic\ngit add .\ngit commit -m "Add new logic"\ngit push origin feature/new-logic',
                    'video_links': [
                        {'title': 'Git & GitHub Tutorial (The Net Ninja)', 'url': 'https://www.youtube.com/watch?v=8JJ101D3knE'},
                        {'title': 'Git Branching Explained (Learn Git Branching)', 'url': 'https://learngitbranching.js.org/'}
                    ],
                    'reading_links': [
                        {'title': 'Pro Git Book', 'url': 'https://git-scm.com/book/en/v2'},
                        {'title': 'GitHub Actions Documentation', 'url': 'https://docs.github.com/en/actions'}
                    ],
                    'exercises': [
                        'Resolve a merge conflict between two branches.',
                        'Set up a GitHub Action to run "python app.py" on every push.',
                        'Use `git rebase` to clean up your commit history.'
                    ],
                    'interview_questions': [
                        'What is the difference between `git merge` and `git rebase`?',
                        'How do you undo the last commit that has already been pushed?',
                        'Explain the concept of GitFlow.'
                    ]
                }
            },
            {
                'title': '3. Containerization (Docker)',
                'description': 'Dockerfiles, Images, Containers, and Docker Compose.',
                'color': '#2496ed',
                'notes': {
                    'explanation': 'Docker allows you to package an application with all its dependencies into a standardized unit called a container. This ensures the app runs identically in development, staging, and production.',
                    'example': '# Dockerfile\nFROM python:3.9\nWORKDIR /app\nCOPY . .\nRUN pip install -r requirements.txt\nCMD ["python", "app.py"]',
                    'video_links': [
                        {'title': 'Docker Tutorial for Beginners (Programming with Mosh)', 'url': 'https://www.youtube.com/watch?v=pTFZFxd4hOI'},
                        {'title': 'Docker Compose in 12 Minutes (Nana)', 'url': 'https://www.youtube.com/watch?v=Qw9zlE3t8Ko'}
                    ],
                    'reading_links': [
                        {'title': 'Docker Curriculum', 'url': 'https://docker-curriculum.com/'},
                        {'title': 'Best Practices for Writing Dockerfiles', 'url': 'https://docs.docker.com/develop/develop-images/dockerfile_best-practices/'}
                    ],
                    'exercises': [
                        'Containerize a simple Flask app and run it on port 5000.',
                        'Use Docker Compose to run a web app and a database together.',
                        'Reduce the size of a Docker image using multi-stage builds.'
                    ],
                    'interview_questions': [
                        'What is the difference between a Container and a Virtual Machine?',
                        'What is a Docker image vs a Docker container?',
                        'Explain how Docker layers work.'
                    ]
                }
            },
            {
                'title': '4. Orchestration (K8s)',
                'description': 'Pods, Deployments, Services, and Nodes.',
                'color': '#326ce5',
                'notes': {
                    'explanation': 'Kubernetes (K8s) is an open-source system for automating deployment, scaling, and management of containerized applications. It handles self-healing, load balancing, and rolling updates.',
                    'example': '# Sample Deployment YAML\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: my-app\nspec:\n  replicas: 3\n  template:\n    spec:\n      containers:\n      - name: my-app\n        image: my-app:v1',
                    'video_links': [
                        {'title': 'Kubernetes Full Course (TechWorld with Nana)', 'url': 'https://www.youtube.com/watch?v=X48VuDVv0do'},
                        {'title': 'K8s Architecture Explained (IBM)', 'url': 'https://www.youtube.com/watch?v=Ww9I0HUXV7Y'}
                    ],
                    'reading_links': [
                        {'title': 'Kubernetes Basics (K8s.io)', 'url': 'https://kubernetes.io/docs/tutorials/kubernetes-basics/'},
                        {'title': 'K8s Cheat Sheet', 'url': 'https://kubernetes.io/docs/reference/kubectl/cheatsheet/'}
                    ],
                    'exercises': [
                        'Deploy a simple app to a Minikube cluster.',
                        'Create a LoadBalancer service to expose your app to the internet.',
                        'Perform a rolling update of an application from v1 to v2.'
                    ],
                    'interview_questions': [
                        'What is a Pod in Kubernetes?',
                        'How does K8s handle self-healing (auto-restart)?',
                        'What is the role of the Kubelet?'
                    ]
                }
            },
            {
                'title': '5. CI/CD Pipelines',
                'description': 'Automating build, test, and deployment workflows.',
                'color': '#ff9800',
                'notes': {
                    'explanation': 'CI/CD (Continuous Integration / Continuous Deployment) scales the software delivery process. CI ensures code is tested on every push, and CD ensures it is deployed to production automatically or with one click.',
                    'example': '# GitHub Action Workflow Snippet\njobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n    - uses: actions/checkout@v2\n    - run: npm install\n    - run: npm test',
                    'video_links': [
                        {'title': 'What is CI/CD? (GitLab)', 'url': 'https://www.youtube.com/watch?v=1uG7Vs-zXEc'},
                        {'title': 'Jenkins Tutorial for Beginners (Edureka)', 'url': 'https://www.youtube.com/watch?v=LFDrDnKPOTg'}
                    ],
                    'reading_links': [
                        {'title': 'Continuous Integration (Martin Fowler)', 'url': 'https://martinfowler.com/articles/originalContinuousIntegration.html'},
                        {'title': 'Azure DevOps CI/CD Guide', 'url': 'https://docs.microsoft.com/en-us/azure/devops/pipelines/get-started/what-is-azure-pipelines'}
                    ],
                    'exercises': [
                        'Build a pipeline that runs unit tests and only deploys if they pass.',
                        'Set up a Jenkins Job that pulls code from GitHub on every commit.',
                        'Implement a "Blue-Green" deployment strategy using a CI/CD tool.'
                    ],
                    'interview_questions': [
                        'What is the difference between Continuous Delivery and Continuous Deployment?',
                        'Name three popular CI/CD tools.',
                        'How do you handle secrets (API keys) in a CI/CD pipeline?'
                    ]
                }
            }
        ]
    },
    'aiml': {
        'title': 'AI & Machine Learning',
        'steps': [
            {
                'title': '1. Math for AI',
                'description': 'Linear Algebra, Calculus, and Probability.',
                'color': '#9c27b0',
                'notes': {
                    'explanation': 'Machine Learning is built on a foundation of mathematics. Linear Algebra helps with data representation (Tensors/Matrices), Calculus helps with optimization (Gradient Descent), and Probability helps with uncertainty.',
                    'example': '# Matrix Multiplicaton in NumPy\nimport numpy as np\nA = np.array([[1, 2], [3, 4]])\nB = np.array([[5, 6], [7, 8]])\nprint(np.dot(A, B))',
                    'video_links': [
                        {'title': 'Mathematics for Machine Learning (Coursera/Imperial College)', 'url': 'https://www.youtube.com/playlist?list=PLiiljHobSjH_f2o-F7O_l4Y5K9hC1mIB2'},
                        {'title': 'Essence of Linear Algebra (3Blue1Brown)', 'url': 'https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab'}
                    ],
                    'reading_links': [
                        {'title': 'Deep Learning Book - Math Chapter', 'url': 'https://www.deeplearningbook.org/contents/part_basis.html'},
                        {'title': 'Math for ML eBook (Marc Deisenroth)', 'url': 'https://mml-book.github.io/'}
                    ],
                    'exercises': [
                        'Calculate the Eigenvalues and Eigenvectors of a 2x2 matrix.',
                        'Use Gradient Descent to find the minimum of the function f(x) = x^2.',
                        'Calculate the conditional probability using Bayes\' Theorem.'
                    ],
                    'interview_questions': [
                        'What is a Tensor?',
                        'Why is Gradient Descent used in Neural Networks?',
                        'Explain the difference between L1 and L2 regularization.'
                    ]
                }
            },
            {
                'title': '2. Supervised Learning',
                'description': 'Regression, SVMs, and Ensemble Methods.',
                'color': '#673ab7',
                'notes': {
                    'explanation': 'Supervised learning is where the model is trained on a labeled dataset. Popular algorithms include Support Vector Machines (SVM), Random Forests, and Gradient Boosting Machines (XGBoost).',
                    'example': 'from xgboost import XGBClassifier\nmodel = XGBClassifier()\nmodel.fit(X_train, y_train)\naccuracy = model.score(X_test, y_test)',
                    'video_links': [
                        {'title': 'XGBoost Explained (StatQuest)', 'url': 'https://www.youtube.com/watch?v=OtD8wVaFm6E'},
                        {'title': 'Support Vector Machines (SVM) - Simply Explained', 'url': 'https://www.youtube.com/watch?v=efR1C6CvhmE'}
                    ],
                    'reading_links': [
                        {'title': 'XGBoost Documentation', 'url': 'https://xgboost.readthedocs.io/'},
                        {'title': 'Ensemble Learning Guide', 'url': 'https://machinelearningmastery.com/ensemble-machine-learning-algorithms-python-scikit-learn/'}
                    ],
                    'exercises': [
                        'Predict house prices using a Random Forest Regressor.',
                        'Classify email as spam or not using an SVM with a RBF kernel.',
                        'Optimize the hyperparameters of an XGBoost model using GridSearchCV.'
                    ],
                    'interview_questions': [
                        'What is the difference between Bagging and Boosting?',
                        'How does a Support Vector Machine find the optimal hyperplane?',
                        'What is Feature Engineering and why is it important?'
                    ]
                }
            },
            {
                'title': '3. Unsupervised Learning',
                'description': 'Clustering, PCA, and Anomaly Detection.',
                'color': '#9c27b0',
                'notes': {
                    'explanation': 'Unsupervised learning finds hidden patterns in unlabeled data. K-Means clustering is used for segmentation, and Principal Component Analysis (PCA) is used for dimensionality reduction.',
                    'example': 'from sklearn.decomposition import PCA\npca = PCA(n_components=2)\nX_reduced = pca.fit_transform(X)',
                    'video_links': [
                        {'title': 'K-Means Clustering (StatQuest)', 'url': 'https://www.youtube.com/watch?v=4b5d3muPQmA'},
                        {'title': 'PCA Main Ideas (StatQuest)', 'url': 'https://www.youtube.com/watch?v=FgakZw6K1QQ'}
                    ],
                    'reading_links': [
                        {'title': 'Unsupervised Learning Guide (Scikit-learn)', 'url': 'https://scikit-learn.org/stable/unsupervised_learning.html'},
                        {'title': 'Anomaly Detection with Isolation Forests', 'url': 'https://scikit-learn.org/stable/modules/outlier_detection.html'}
                    ],
                    'exercises': [
                        'Segment customers into groups based on their spending habits using K-Means.',
                        'Use PCA to visualize a high-dimensional dataset in 2D.',
                        'Detect fraudulent transactions using an Isolation Forest model.'
                    ],
                    'interview_questions': [
                        'What is the "Curse of Dimensionality"?',
                        'How do you choose the right number of clusters (K) in K-Means?',
                        'What is the difference between PCA and LDA?'
                    ]
                }
            },
            {
                'title': '4. Natural Language Processing',
                'description': 'Tokenization, Embeddings, and Transformers.',
                'color': '#673ab7',
                'notes': {
                    'explanation': 'NLP allows machines to understand and process human language. Modern NLP relies on Transformers (BERT, GPT) and Large Language Models (LLMs).',
                    'example': 'from transformers import pipeline\nsentiment_pipeline = pipeline("sentiment-analysis")\nprint(sentiment_pipeline("I love this AI Tutor!"))',
                    'video_links': [
                        {'title': 'Natural Language Processing Crash Course', 'url': 'https://www.youtube.com/watch?v=fNxaJsNG3-s'},
                        {'title': 'Attention is All You Need (Transformer Paper Explained)', 'url': 'https://www.youtube.com/watch?v=S27zZH7U_nE'}
                    ],
                    'reading_links': [
                        {'title': 'Hugging Face Course', 'url': 'https://huggingface.co/learn/nlp-course'},
                        {'title': 'Illustrated Guide to Transformers (Jay Alammar)', 'url': 'https://jalammar.github.io/illustrated-transformer/'}
                    ],
                    'exercises': [
                        'Build a simple chatbot using the OpenAI API.',
                        'Perform sentiment analysis on a set of movie reviews.',
                        'Fine-tune a BERT model for name-entity recognition (NER).'
                    ],
                    'interview_questions': [
                        'What is Word Embedding (e.g., Word2Vec)?',
                        'Explain the "Attention Mechanism" in Transformers.',
                        'What is the difference between Stemming and Lemmatization?'
                    ]
                }
            },
            {
                'title': '5. Computer Vision',
                'description': 'Image processing, CNNs, and Object Detection.',
                'color': '#9c27b0',
                'notes': {
                    'explanation': 'Computer Vision enables machines to "see". Convolutional Neural Networks (CNNs) are the standard for image classification, while YOLO (You Only Look Once) is popular for real-time object detection.',
                    'example': 'import cv2\nimage = cv2.imread("face.jpg")\ngray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)\n# Detect faces using Haar Cascades or DL models',
                    'video_links': [
                        {'title': 'Convolutional Neural Networks (CNN) Explained', 'url': 'https://www.youtube.com/watch?v=YRhxdVk_nDQ'},
                        {'title': 'Object Detection with YOLOv8', 'url': 'https://www.youtube.com/watch?v=mvGHEhN3Y3c'}
                    ],
                    'reading_links': [
                        {'title': 'OpenCV Tutorials', 'url': 'https://docs.opencv.org/4.x/d9/df8/tutorial_root.html'},
                        {'title': 'CNNs for Visual Recognition (Stanford CS231n)', 'url': 'https://cs231n.github.io/'}
                    ],
                    'exercises': [
                        'Build a CNN to identify digits from the MNIST dataset.',
                        'Use a pre-trained ResNet model to classify objects in your room.',
                        'Implement face detection using OpenCV or MediaPipe.'
                    ],
                    'interview_questions': [
                        'How does a Convolutional layer work?',
                        'What is Data Augmentation in the context of images?',
                        'Explain the difference between Image Classification and Object Detection.'
                    ]
                }
            }
        ]
    }
}
