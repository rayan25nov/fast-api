# React.js Interview Preparation (2 YOE)

---

## Topics Overview

### 1. JavaScript Core Fundamentals

- `var` vs `let` vs `const`
- Hoisting (variables, functions, classes)
- Closures and lexical scope
- `this` keyword (binding rules, arrow functions)
- Prototypal inheritance and prototype chain
- Event loop, call stack, microtasks vs macrotasks
- Promises, `async`/`await`, Promise chaining
- `setTimeout`, `setInterval`, `requestAnimationFrame`
- Destructuring (arrays, objects, nested)
- Spread/rest operators
- Template literals and tagged templates
- `Map`, `Set`, `WeakMap`, `WeakSet`
- Symbol and iterators
- Optional chaining (`?.`) and nullish coalescing (`??`)
- Array methods: `map`, `filter`, `reduce`, `find`, `some`, `every`, `flat`, `flatMap`
- Object methods: `Object.keys`, `Object.values`, `Object.entries`, `Object.assign`, `Object.freeze`
- Deep copy vs shallow copy (`structuredClone`)
- Debouncing and throttling
- Currying and partial application
- Event delegation and bubbling/capturing
- `call`, `apply`, `bind`

### 2. TypeScript Essentials

- Basic types (`string`, `number`, `boolean`, `any`, `unknown`, `never`, `void`)
- Interfaces vs types
- Generics (functions, components, constraints)
- Union types and intersection types
- Type narrowing and type guards (`typeof`, `instanceof`, `in`, discriminated unions)
- Utility types (`Partial`, `Required`, `Pick`, `Omit`, `Record`, `Readonly`, `ReturnType`)
- Enums vs const enums vs literal unions
- `as const` assertions
- Module augmentation and declaration merging
- `keyof`, `typeof`, mapped types, conditional types
- React-specific types (`FC`, `ReactNode`, `ComponentProps`, `PropsWithChildren`)

### 3. React Fundamentals

- JSX and how it compiles (React.createElement)
- Components: functional vs class (history and why functional won)
- Props: passing, destructuring, default values, children
- State: `useState`, initializer function
- Conditional rendering patterns
- Lists and keys (why keys matter, index as key pitfalls)
- Event handling (synthetic events, event pooling)
- Forms: controlled vs uncontrolled components
- Refs: `useRef` for DOM access and mutable values
- Fragments (`<>...</>` and `<React.Fragment>`)
- Portals (`createPortal`)
- Strict Mode and its purpose
- Component composition patterns

### 4. React Hooks (Deep Dive)

- `useState` — state updates, batching, functional updates
- `useEffect` — dependency array, cleanup, common pitfalls
- `useContext` — context API, provider pattern
- `useReducer` — complex state logic, dispatch pattern
- `useMemo` — memoizing expensive computations
- `useCallback` — memoizing functions, when to use
- `useRef` — DOM refs, storing mutable values without re-render
- `useLayoutEffect` — vs `useEffect`, when to use
- `useId` — generating unique IDs for accessibility
- `useTransition` — concurrent features, non-urgent updates
- `useDeferredValue` — deferring re-renders
- `useSyncExternalStore` — subscribing to external stores
- Custom hooks — extracting and sharing logic
- Rules of hooks (why they exist, what breaks)

### 4.1 React Hooks — Execution Order & Sequence (Interview Gold)

Understanding the **exact order** in which hooks fire is one of the most commonly asked React questions.

---

#### All Hooks at a Glance (Ordered by Execution)

| #  | Hook                    | When It Runs                                           | Sync/Async |
|----|-------------------------|--------------------------------------------------------|------------|
| 1  | `useState`              | During render (initializer runs only on first render)  | Sync       |
| 2  | `useReducer`            | During render (like useState but with reducer)         | Sync       |
| 3  | `useContext`            | During render (reads nearest provider value)           | Sync       |
| 4  | `useMemo`               | During render (before return)                          | Sync       |
| 5  | `useCallback`           | During render (before return)                          | Sync       |
| 6  | `useRef`                | During render (initializer runs only on first render)  | Sync       |
| 7  | `useId`                 | During render                                          | Sync       |
| 8  | **JSX return**          | Component returns JSX                                  | Sync       |
| 9  | **DOM mutation**        | React commits changes to the DOM                       | Sync       |
| 10 | `useLayoutEffect`       | After DOM mutation, BEFORE browser paint               | Sync       |
| 11 | **Browser paints**      | Screen is visually updated                             | —          |
| 12 | `useEffect`             | After browser paint (asynchronous)                     | Async      |
| 13 | `useTransition`         | Marks updates as non-urgent (concurrent)               | Async      |
| 14 | `useDeferredValue`      | Defers re-render with stale value (concurrent)         | Async      |

---

#### SCENARIO 1: Single Component — Initial Mount

```jsx
import { useState, useEffect, useLayoutEffect, useMemo, useCallback, useRef, useId } from 'react';

function App() {
  console.log('1. Component RENDER starts');

  const [count, setCount] = useState(() => {
    console.log('2. useState initializer');
    return 0;
  });

  const id = useId();
  console.log('3. useId:', id);

  const ref = useRef(null);
  console.log('4. useRef created');

  const doubled = useMemo(() => {
    console.log('5. useMemo runs');
    return count * 2;
  }, [count]);

  const handleClick = useCallback(() => {
    console.log('useCallback — this logs only when called, not during render');
    setCount((c) => c + 1);
  }, []);
  console.log('6. useCallback reference created');

  useLayoutEffect(() => {
    console.log('8. useLayoutEffect — DOM is updated, but browser has NOT painted yet');
    return () => {
      console.log('useLayoutEffect CLEANUP');
    };
  }, []);

  useEffect(() => {
    console.log('9. useEffect — browser has painted, this runs async');
    return () => {
      console.log('useEffect CLEANUP');
    };
  }, []);

  console.log('7. Component RENDER ends (returning JSX)');

  return (
    <div>
      <p ref={ref}>Count: {count} | Doubled: {doubled}</p>
      <button onClick={handleClick}>Increment</button>
    </div>
  );
}
```

**Console output on INITIAL MOUNT:**

```
1. Component RENDER starts
2. useState initializer
3. useId: :r0:
4. useRef created
5. useMemo runs
6. useCallback reference created
7. Component RENDER ends (returning JSX)
   ── React commits DOM changes ──
8. useLayoutEffect — DOM is updated, but browser has NOT painted yet
   ── Browser paints the screen ──
9. useEffect — browser has painted, this runs async
```

---

#### SCENARIO 2: Single Component — Re-render (After State Update)

When you click the button and `setCount` fires:

**Console output on RE-RENDER:**

```
1. Component RENDER starts
   (useState initializer does NOT run again)
3. useId: :r0:
4. useRef created
5. useMemo runs            ← runs because `count` changed in deps
6. useCallback reference created
7. Component RENDER ends (returning JSX)
   ── React commits DOM changes ──
   useLayoutEffect CLEANUP  ← old cleanup runs first
8. useLayoutEffect — DOM is updated, but browser has NOT painted yet
   ── Browser paints the screen ──
   useEffect CLEANUP        ← old cleanup runs first
9. useEffect — browser has painted, this runs async
```

**Key takeaway:** Cleanup functions run BEFORE the new effect, not on unmount only.

---

#### SCENARIO 3: Parent + Child — Mount Order

```jsx
function Child() {
  console.log('Child: RENDER');

  useLayoutEffect(() => {
    console.log('Child: useLayoutEffect');
    return () => console.log('Child: useLayoutEffect CLEANUP');
  });

  useEffect(() => {
    console.log('Child: useEffect');
    return () => console.log('Child: useEffect CLEANUP');
  });

  return <p>I am Child</p>;
}

function Parent() {
  console.log('Parent: RENDER');

  useLayoutEffect(() => {
    console.log('Parent: useLayoutEffect');
    return () => console.log('Parent: useLayoutEffect CLEANUP');
  });

  useEffect(() => {
    console.log('Parent: useEffect');
    return () => console.log('Parent: useEffect CLEANUP');
  });

  return (
    <div>
      <p>I am Parent</p>
      <Child />
    </div>
  );
}
```

**Console output on MOUNT:**

```
Parent: RENDER
Child: RENDER
Child: useLayoutEffect       ← child effects fire FIRST (bottom-up)
Parent: useLayoutEffect
Child: useEffect             ← child effects fire FIRST (bottom-up)
Parent: useEffect
```

**Rule: Effects fire bottom-up (child first, then parent).** React renders top-down but commits/fires effects bottom-up.

---

#### SCENARIO 4: Parent + Child — Re-render (Parent state changes)

When parent re-renders (e.g., parent state update):

```
Parent: RENDER
Child: RENDER
Child: useLayoutEffect CLEANUP
Child: useLayoutEffect
Parent: useLayoutEffect CLEANUP
Parent: useLayoutEffect
Child: useEffect CLEANUP
Child: useEffect
Parent: useEffect CLEANUP
Parent: useEffect
```

---

#### SCENARIO 5: Unmount Order

When the component tree unmounts:

```
Parent: useLayoutEffect CLEANUP  ← layout cleanups: top-down (parent first)
Child: useLayoutEffect CLEANUP
Parent: useEffect CLEANUP        ← effect cleanups: top-down (parent first)
Child: useEffect CLEANUP
```

**Note:** Unmount cleanups run top-down (parent first), which is the OPPOSITE of mount order.

---

#### SCENARIO 6: useReducer vs useState Execution Order

```jsx
function App() {
  console.log('1. Render starts');

  const [count, setCount] = useState(0);
  console.log('2. useState — count:', count);

  const [state, dispatch] = useReducer((state, action) => {
    console.log('useReducer reducer called with action:', action);
    return { ...state, value: state.value + 1 };
  }, { value: 0 });
  console.log('3. useReducer — value:', state.value);

  console.log('4. Render ends');
  return <div>{count} - {state.value}</div>;
}
```

**Console output on MOUNT:**

```
1. Render starts
2. useState — count: 0
3. useReducer — value: 0
4. Render ends
```

**On dispatch({ type: 'increment' }):**

```
useReducer reducer called with action: { type: 'increment' }
1. Render starts
2. useState — count: 0
3. useReducer — value: 1
4. Render ends
```

---

#### SCENARIO 7: useLayoutEffect vs useEffect — Visual Difference

```jsx
function FlickerDemo() {
  const [color, setColor] = useState('red');

  // This WILL cause flicker — runs after paint
  useEffect(() => {
    if (color === 'red') {
      setColor('blue');  // user sees red briefly, then blue
    }
  }, [color]);

  return <div style={{ background: color, height: 100 }}>Box</div>;
}

function NoFlickerDemo() {
  const [color, setColor] = useState('red');

  // This will NOT cause flicker — runs before paint
  useLayoutEffect(() => {
    if (color === 'red') {
      setColor('blue');  // user never sees red
    }
  }, [color]);

  return <div style={{ background: color, height: 100 }}>Box</div>;
}
```

---

#### SCENARIO 8: Strict Mode Double Invocation (Development Only)

In React 18+ with `<StrictMode>`, React deliberately double-invokes certain functions to help find bugs:

```jsx
function App() {
  console.log('RENDER');

  useState(() => {
    console.log('useState initializer');
    return 0;
  });

  useMemo(() => {
    console.log('useMemo');
    return 42;
  }, []);

  useEffect(() => {
    console.log('useEffect MOUNT');
    return () => console.log('useEffect CLEANUP');
  }, []);

  return <div>Hello</div>;
}
```

**Console in development with StrictMode:**

```
RENDER
useState initializer
useMemo
RENDER                    ← second render (StrictMode)
useMemo                   ← (initializer not called again)
useEffect MOUNT
useEffect CLEANUP         ← StrictMode unmounts...
useEffect MOUNT           ← ...and remounts to test cleanup
```

---

#### Complete Hook Execution Cheatsheet

```
┌────────────────────────────────────────────────────────┐
│                    RENDER PHASE                        │
│  (Pure, no side effects, may be called multiple times) │
│                                                        │
│  1. Function body executes top to bottom               │
│  2. useState / useReducer — initialize or return state │
│  3. useContext — read context value                     │
│  4. useRef — create/return ref object                  │
│  5. useMemo — compute and cache value                  │
│  6. useCallback — cache function reference             │
│  7. useId — generate stable ID                         │
│  8. Return JSX                                         │
├────────────────────────────────────────────────────────┤
│                    COMMIT PHASE                        │
│  (React updates the real DOM)                          │
│                                                        │
│  9.  Old useLayoutEffect cleanups run                  │
│  10. useLayoutEffect callbacks run                     │
│      (DOM is updated, browser has NOT painted)         │
├────────────────────────────────────────────────────────┤
│                  BROWSER PAINT                         │
│  (User sees the updated screen)                        │
├────────────────────────────────────────────────────────┤
│                 POST-PAINT PHASE                       │
│                                                        │
│  11. Old useEffect cleanups run                        │
│  12. useEffect callbacks run                           │
│      (Async, non-blocking)                             │
└────────────────────────────────────────────────────────┘
```

---

### 5. React Advanced Patterns

- Higher-Order Components (HOC)
- Render props pattern
- Compound components
- Controlled vs uncontrolled component patterns
- Provider pattern
- Container/presentational pattern
- Slot pattern
- Polymorphic components
- Headless components
- State machines in React (`useReducer` or XState)

### 6. State Management

- Local state (`useState`, `useReducer`)
- Lifting state up / prop drilling problem
- Context API (when to use, performance caveats)
- Redux Toolkit (slices, `createAsyncThunk`, RTK Query)
- Zustand (lightweight alternative)
- Jotai / Recoil (atomic state)
- React Query / TanStack Query (server state vs client state)
- When to use which state management approach

### 7. React Performance Optimization

- Re-render causes and how to prevent unnecessary renders
- `React.memo` — shallow comparison, custom comparator
- `useMemo` and `useCallback` — when they help, when they hurt
- Code splitting with `React.lazy` and `Suspense`
- Virtualization (react-window, react-virtuoso)
- Image optimization and lazy loading
- Bundle analysis (webpack-bundle-analyzer)
- Tree shaking
- React DevTools Profiler
- Avoiding inline object/function creation in JSX
- Key prop optimization
- `useTransition` for non-blocking updates

### 8. React Router

- `BrowserRouter` vs `HashRouter`
- Route definition (`Route`, `Routes`)
- Dynamic routes and URL parameters (`useParams`)
- Nested routes and `Outlet`
- Programmatic navigation (`useNavigate`)
- Query parameters (`useSearchParams`)
- Protected/private routes
- Lazy loading routes
- Route loaders and actions (v6.4+)
- `Navigate` component for redirects
- `useLocation`, `useMatch`

### 9. Styling in React

- CSS Modules
- Styled-components / Emotion (CSS-in-JS)
- Tailwind CSS
- Sass/SCSS
- Inline styles (when acceptable)
- CSS variables with React
- Responsive design patterns
- Theme implementation (dark mode)
- CSS-in-JS vs utility-first vs CSS modules trade-offs

### 10. Forms & Validation

- Controlled components for forms
- React Hook Form (register, validation, errors, watch)
- Formik (basics)
- Yup / Zod for schema validation
- Form submission handling
- Multi-step forms
- Dynamic form fields
- File upload handling
- Debounced search inputs

### 11. API Integration

- `fetch` API and `axios`
- REST API consumption patterns
- Error handling strategies
- Loading and error states
- Abort controller for cancellation
- TanStack Query / React Query (queries, mutations, caching, invalidation)
- SWR (stale-while-revalidate)
- Optimistic updates
- Pagination (offset, cursor, infinite scroll)
- Interceptors and request/response transformation
- Environment variables for API URLs

### 12. Testing

- Jest fundamentals (describe, it, expect, matchers)
- React Testing Library (RTL) philosophy — test behavior, not implementation
- Rendering components (`render`, `screen`)
- Querying elements (`getBy`, `queryBy`, `findBy`, roles, text, test IDs)
- User events (`userEvent` vs `fireEvent`)
- Mocking: modules, functions, API calls
- `msw` (Mock Service Worker) for API mocking
- Testing hooks (`renderHook`)
- Testing async behavior (`waitFor`, `findBy`)
- Snapshot testing (when appropriate)
- Integration tests vs unit tests for components
- Testing context providers
- Coverage targets and strategies

### 13. Build Tools & Ecosystem

- Vite (why it's fast, config basics)
- Webpack (basics: loaders, plugins, entry/output)
- Rspack / Turbopack (next-gen bundlers)
- Babel vs SWC
- ESLint and Prettier configuration
- Husky and lint-staged (pre-commit hooks)
- Environment variables (`.env` files, `VITE_` / `REACT_APP_` prefixes)
- Monorepo tools (Nx, Turborepo)
- Package managers (npm, yarn, pnpm)

### 14. Next.js (Bonus — Commonly Asked)

- Pages router vs App router
- SSR vs SSG vs ISR vs CSR
- `getServerSideProps`, `getStaticProps`, `getStaticPaths`
- Server components vs client components
- API routes
- File-based routing
- Image optimization (`next/image`)
- Middleware
- When to use Next.js vs plain React

### 15. Web Fundamentals

- How the browser renders a page (Critical Rendering Path)
- DOM and Virtual DOM
- Reconciliation algorithm (React Fiber)
- HTTP/1.1 vs HTTP/2 vs HTTP/3
- CORS (what it is, how to handle)
- Cookies vs localStorage vs sessionStorage
- Web Vitals (LCP, FID, CLS, INP)
- Accessibility (ARIA roles, semantic HTML, keyboard navigation)
- SEO basics for SPAs
- Service workers and PWA basics
- WebSockets basics

### 16. Design Patterns & Architecture

- Feature-based folder structure
- Atomic design
- Clean architecture for frontend
- Separation of concerns (hooks, services, components, utils)
- DRY, KISS, YAGNI principles
- Error boundaries
- Suspense boundaries
- Module pattern
- Observer pattern (event emitters)
- Singleton pattern (for services)

### 17. Git & Collaboration

- Git branching strategies (GitFlow, trunk-based)
- Pull request best practices
- Code review etiquette
- Conventional commits
- Merge vs rebase

---

## Questions & Answers

### JavaScript Core

**1. What is the difference between `var`, `let`, and `const`?**

| Feature | `var` | `let` | `const` |
|---------|-------|-------|---------|
| Scope | Function | Block | Block |
| Hoisting | Yes (initialized to `undefined`) | Yes (TDZ, not initialized) | Yes (TDZ, not initialized) |
| Re-declaration | Allowed | Not allowed | Not allowed |
| Re-assignment | Allowed | Allowed | Not allowed |

```javascript
var x = 1;  // function scoped
let y = 2;  // block scoped
const z = 3; // block scoped, cannot reassign

const obj = { a: 1 };
obj.a = 2;  // allowed — const prevents reassignment of the binding, not mutation
```

Default to `const`. Use `let` when you need to reassign. Never use `var`.

---

**2. Explain hoisting with examples for variables and functions.**

Hoisting moves declarations to the top of their scope during compilation.

```javascript
console.log(a); // undefined (var is hoisted and initialized to undefined)
var a = 5;

console.log(b); // ReferenceError: Cannot access 'b' before initialization
let b = 5;

greet(); // "Hello!" — function declarations are fully hoisted
function greet() { console.log("Hello!"); }

sayBye(); // TypeError: sayBye is not a function
var sayBye = function() { console.log("Bye!"); };
// var sayBye is hoisted as undefined, the function assignment is not
```

---

**3. What is a closure? Give a practical example.**

A closure is a function that retains access to its lexical scope even when executed outside that scope.

```javascript
function createCounter() {
  let count = 0;
  return {
    increment: () => ++count,
    getCount: () => count,
  };
}

const counter = createCounter();
counter.increment(); // 1
counter.increment(); // 2
counter.getCount();  // 2
// count is not accessible directly, but the returned functions "close over" it
```

Practical uses: data privacy, event handlers, partial application, React hooks internally use closures.

---

**4. Explain the `this` keyword. How does it behave in arrow functions vs regular functions?**

`this` depends on **how the function is called**, not where it's defined:

```javascript
const obj = {
  name: "Alice",
  regular: function() {
    console.log(this.name); // "Alice" — this = obj (implicit binding)
  },
  arrow: () => {
    console.log(this.name); // undefined — arrow inherits this from enclosing scope (global/module)
  },
};

obj.regular(); // "Alice"
obj.arrow();   // undefined
```

| Call style | `this` value |
|-----------|-------------|
| `obj.method()` | `obj` |
| `func()` | `undefined` (strict) / `window` (sloppy) |
| `new Func()` | new instance |
| `func.call(x)` | `x` |
| Arrow function | Inherited from enclosing scope (lexical) |

Arrow functions **don't have their own `this`** — they inherit it lexically. That's why they're great for callbacks in React.

---

**5. What is the event loop? Explain call stack, microtasks, and macrotasks.**

The event loop is how JavaScript handles async operations in a single-threaded environment.

1. **Call stack** — executes synchronous code (LIFO)
2. **Microtask queue** — `Promise.then`, `queueMicrotask`, `MutationObserver` (higher priority)
3. **Macrotask queue** — `setTimeout`, `setInterval`, `setImmediate`, I/O (lower priority)

Order: Call stack empties → **all** microtasks → **one** macrotask → repeat.

```javascript
console.log("1");                          // sync
setTimeout(() => console.log("2"), 0);     // macrotask
Promise.resolve().then(() => console.log("3")); // microtask
console.log("4");                          // sync

// Output: 1, 4, 3, 2
```

---

**6. What is the difference between `==` and `===`?**

- `==` (loose equality) — performs **type coercion** before comparing
- `===` (strict equality) — no coercion, both value **and** type must match

```javascript
0 == ""       // true  (both coerced to 0)
0 === ""      // false (number vs string)
null == undefined  // true
null === undefined // false
1 == "1"      // true
1 === "1"     // false
```

Always use `===` to avoid unexpected coercion bugs.

---

**7. Explain Promises. What are the three states of a Promise?**

A Promise represents a future value. Three states:
1. **Pending** — initial state, operation in progress
2. **Fulfilled** — operation completed successfully (`.then()` is called)
3. **Rejected** — operation failed (`.catch()` is called)

```javascript
const promise = new Promise((resolve, reject) => {
  setTimeout(() => resolve("done"), 1000);
});

promise
  .then((result) => console.log(result))   // "done"
  .catch((error) => console.error(error))
  .finally(() => console.log("cleanup"));  // always runs

// Chaining
fetch("/api/users")
  .then((res) => res.json())
  .then((data) => console.log(data))
  .catch((err) => console.error(err));
```

---

**8. What is `async`/`await`? How does it relate to Promises?**

`async`/`await` is syntactic sugar over Promises, making async code look synchronous:

```javascript
// Promise chain
function fetchUser(id) {
  return fetch(`/api/users/${id}`)
    .then(res => res.json())
    .then(data => data);
}

// async/await — same thing, cleaner
async function fetchUser(id) {
  const res = await fetch(`/api/users/${id}`);
  const data = await res.json();
  return data;
}

// Error handling
async function fetchUser(id) {
  try {
    const res = await fetch(`/api/users/${id}`);
    return await res.json();
  } catch (error) {
    console.error("Failed:", error);
  }
}
```

An `async` function always returns a Promise. `await` pauses execution until the Promise settles.

---

**9. What is the difference between `map`, `forEach`, `filter`, and `reduce`?**

```javascript
const nums = [1, 2, 3, 4, 5];

// map — transforms each element, returns NEW array
nums.map(n => n * 2);           // [2, 4, 6, 8, 10]

// forEach — executes side effect for each element, returns undefined
nums.forEach(n => console.log(n));

// filter — keeps elements that pass the test, returns NEW array
nums.filter(n => n > 3);        // [4, 5]

// reduce — accumulates into a single value
nums.reduce((sum, n) => sum + n, 0);  // 15
```

| Method | Returns | Chainable | Use case |
|--------|---------|-----------|----------|
| `map` | New array | Yes | Transform data |
| `forEach` | `undefined` | No | Side effects |
| `filter` | New array | Yes | Subset of data |
| `reduce` | Single value | Yes | Aggregation |

---

**10. Explain prototypal inheritance.**

In JavaScript, objects inherit from other objects through the **prototype chain**. Every object has an internal `[[Prototype]]` link.

```javascript
const animal = {
  eat() { return "eating"; }
};

const dog = Object.create(animal);
dog.bark = function() { return "woof"; };

dog.bark();  // "woof" — own method
dog.eat();   // "eating" — inherited from animal via prototype chain

// ES6 class syntax (syntactic sugar over prototypes)
class Animal {
  eat() { return "eating"; }
}
class Dog extends Animal {
  bark() { return "woof"; }
}
```

When you access a property, JS looks on the object first, then its prototype, then the prototype's prototype, until `null`.

---

**11. What is event delegation? Why is it useful?**

Instead of attaching event listeners to every child element, attach **one listener to the parent** and use `event.target` to identify which child was clicked.

```javascript
// BAD: listener on every button
document.querySelectorAll("button").forEach(btn => {
  btn.addEventListener("click", handleClick);
});

// GOOD: one listener on parent
document.getElementById("button-container").addEventListener("click", (e) => {
  if (e.target.matches("button")) {
    handleClick(e);
  }
});
```

Benefits: fewer event listeners (better memory), works for dynamically added elements, simpler cleanup.

---

**12. Explain debouncing and throttling. When would you use each?**

**Debounce** — waits until the user **stops** doing something, then fires once.
```javascript
function debounce(fn, delay) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), delay);
  };
}
const debouncedSearch = debounce(search, 300); // search input
```

**Throttle** — fires at most once every N milliseconds, regardless of how many times triggered.
```javascript
function throttle(fn, limit) {
  let inThrottle;
  return (...args) => {
    if (!inThrottle) {
      fn(...args);
      inThrottle = true;
      setTimeout(() => (inThrottle = false), limit);
    }
  };
}
const throttledScroll = throttle(onScroll, 100); // scroll handler
```

Use **debounce** for: search inputs, resize handlers, form validation.
Use **throttle** for: scroll events, mouse move, API polling.

---

**13. What is the difference between shallow copy and deep copy? How do you deep copy an object?**

```javascript
const original = { a: 1, nested: { b: 2 } };

// Shallow copy — nested objects are still references
const shallow = { ...original };
shallow.nested.b = 99;
console.log(original.nested.b); // 99 — mutated!

// Deep copy options
const deep1 = structuredClone(original);   // built-in (best)
const deep2 = JSON.parse(JSON.stringify(original)); // works but loses functions, dates, undefined
```

`structuredClone()` (available in modern browsers and Node 17+) is the best built-in option. It handles circular references, Dates, Maps, Sets, etc.

---

**14. Explain `call`, `apply`, and `bind` with examples.**

All three set the `this` value for a function:

```javascript
function greet(greeting, punctuation) {
  return `${greeting}, ${this.name}${punctuation}`;
}

const user = { name: "Alice" };

// call — invokes immediately, args passed individually
greet.call(user, "Hello", "!");        // "Hello, Alice!"

// apply — invokes immediately, args passed as array
greet.apply(user, ["Hello", "!"]);     // "Hello, Alice!"

// bind — returns NEW function with this bound (doesn't invoke)
const boundGreet = greet.bind(user);
boundGreet("Hi", ".");                 // "Hi, Alice."
```

---

**15. What is currying? Write a curried function.**

Currying transforms a function with multiple arguments into a sequence of functions, each taking a single argument.

```javascript
// Regular
function add(a, b, c) { return a + b + c; }
add(1, 2, 3); // 6

// Curried
function curriedAdd(a) {
  return function(b) {
    return function(c) {
      return a + b + c;
    };
  };
}
curriedAdd(1)(2)(3); // 6

// Arrow syntax
const curriedAdd = a => b => c => a + b + c;

// Practical use
const withTax = rate => price => price * (1 + rate);
const withVAT = withTax(0.2);
withVAT(100);  // 120
withVAT(50);   // 60
```

---

**16. What is the difference between `null` and `undefined`?**

- `undefined` — variable declared but not assigned, or missing function parameter, or missing object property. Set by JavaScript.
- `null` — intentional absence of value. Set by the developer.

```javascript
let a;
console.log(a);        // undefined
console.log(typeof a); // "undefined"

let b = null;
console.log(b);        // null
console.log(typeof b); // "object" (historical bug in JS)

null == undefined   // true
null === undefined  // false
```

---

**17. Explain optional chaining and nullish coalescing.**

```javascript
// Optional chaining (?.) — short-circuits to undefined if any part is null/undefined
const city = user?.address?.city;        // instead of user && user.address && user.address.city
const first = arr?.[0];                  // array access
const result = obj?.method?.();          // method call

// Nullish coalescing (??) — provides default only for null/undefined (NOT for 0, "", false)
const name = user.name ?? "Anonymous";
const count = data.count ?? 0;

// vs OR (||) which treats 0, "", false as falsy
const count = data.count || 10;  // if count is 0, returns 10 (usually wrong!)
const count = data.count ?? 10;  // if count is 0, returns 0 (correct!)
```

---

**18. What is `Symbol`? When would you use it?**

`Symbol` creates a unique, immutable primitive value. No two symbols are equal.

```javascript
const id = Symbol("id");
const id2 = Symbol("id");
console.log(id === id2); // false — always unique

const user = { name: "Alice", [id]: 42 };
console.log(user[id]); // 42

// Symbols are not enumerable
Object.keys(user);          // ["name"] — symbol not included
JSON.stringify(user);       // '{"name":"Alice"}' — symbol not included
```

Use cases: unique object keys (avoid collisions), well-known symbols (`Symbol.iterator`, `Symbol.toPrimitive`), library/framework internals.

---

**19. Explain `WeakMap` and `WeakSet`. How are they different from `Map` and `Set`?**

| Feature | Map/Set | WeakMap/WeakSet |
|---------|---------|-----------------|
| Key types | Any | Objects only |
| Garbage collection | Prevents GC of keys | Allows GC (weak reference) |
| Iterable | Yes | No |
| `.size` | Yes | No |

```javascript
let obj = { name: "Alice" };
const weakMap = new WeakMap();
weakMap.set(obj, "metadata");

obj = null; // obj is garbage collected, WeakMap entry automatically removed
```

Use cases: storing metadata about objects without preventing GC, caching DOM nodes, private data for classes.

---

**20. What is the temporal dead zone?**

The TDZ is the period between entering a scope and the variable's declaration being processed. Accessing `let`/`const` variables in the TDZ throws a `ReferenceError`.

```javascript
console.log(x); // ReferenceError: Cannot access 'x' before initialization
let x = 5;      // TDZ ends here

// var doesn't have TDZ
console.log(y); // undefined (hoisted)
var y = 5;
```

The TDZ exists to catch bugs — accessing variables before they're declared is almost always a mistake.

---

### TypeScript

**21. What is the difference between `interface` and `type` in TypeScript?**

```typescript
// Interface — for object shapes, supports extending and declaration merging
interface User {
  name: string;
  age: number;
}
interface Admin extends User {
  role: string;
}

// Type — more versatile, supports unions, intersections, primitives
type Status = "active" | "inactive";
type UserOrAdmin = User | Admin;
type StringOrNumber = string | number;
```

| Feature | `interface` | `type` |
|---------|------------|--------|
| Object shapes | Yes | Yes |
| Extends/inherits | `extends` | `&` (intersection) |
| Declaration merging | Yes | No |
| Unions/intersections | No | Yes |
| Primitives, tuples | No | Yes |

Use `interface` for objects/classes. Use `type` for unions, intersections, and computed types.

---

**22. Explain generics with a React component example.**

Generics let you create reusable components/functions that work with any type:

```typescript
// Generic function
function getFirst<T>(arr: T[]): T {
  return arr[0];
}
getFirst<string>(["a", "b"]); // type: string
getFirst([1, 2, 3]);           // inferred as number

// Generic React component
interface ListProps<T> {
  items: T[];
  renderItem: (item: T) => React.ReactNode;
}

function List<T>({ items, renderItem }: ListProps<T>) {
  return <ul>{items.map(renderItem)}</ul>;
}

<List items={users} renderItem={(user) => <li>{user.name}</li>} />
```

---

**23. What is type narrowing? Name four ways to narrow types.**

Type narrowing refines a broad type to a more specific one:

```typescript
// 1. typeof
function process(value: string | number) {
  if (typeof value === "string") {
    value.toUpperCase(); // TS knows it's string here
  }
}

// 2. instanceof
if (error instanceof TypeError) {
  error.message; // TS knows it's TypeError
}

// 3. in operator
interface Cat { meow(): void; }
interface Dog { bark(): void; }
function speak(animal: Cat | Dog) {
  if ("meow" in animal) animal.meow();
}

// 4. Discriminated unions
interface Circle { kind: "circle"; radius: number; }
interface Square { kind: "square"; side: number; }
type Shape = Circle | Square;
function area(shape: Shape) {
  switch (shape.kind) {
    case "circle": return Math.PI * shape.radius ** 2;
    case "square": return shape.side ** 2;
  }
}
```

---

**24. Explain utility types: `Partial`, `Pick`, `Omit`, `Record`.**

```typescript
interface User {
  id: number;
  name: string;
  email: string;
  age: number;
}

// Partial<T> — all fields optional
type UpdateUser = Partial<User>;  // { id?: number; name?: string; ... }

// Pick<T, Keys> — select specific fields
type UserPreview = Pick<User, "id" | "name">;  // { id: number; name: string }

// Omit<T, Keys> — remove specific fields
type UserWithoutEmail = Omit<User, "email">;  // { id, name, age }

// Record<Keys, Value> — create object type with specific keys and value type
type UserMap = Record<string, User>;  // { [key: string]: User }
type StatusCount = Record<"active" | "inactive", number>;  // { active: number; inactive: number }
```

---

**25. What is the difference between `any`, `unknown`, and `never`?**

```typescript
// any — opts out of type checking entirely (avoid!)
let a: any = 42;
a.foo.bar;  // no error, but will crash at runtime

// unknown — type-safe version of any, must narrow before use
let b: unknown = 42;
// b.toFixed();  // Error: Object is of type 'unknown'
if (typeof b === "number") {
  b.toFixed();   // OK after narrowing
}

// never — represents values that never occur
function throwError(msg: string): never {
  throw new Error(msg);  // function never returns
}

// Exhaustiveness checking
type Color = "red" | "blue";
function handle(color: Color) {
  switch (color) {
    case "red": return;
    case "blue": return;
    default:
      const exhaustive: never = color; // Error if a case is missing
  }
}
```

---

**26. How do you type React props, state, and event handlers in TypeScript?**

```typescript
// Props
interface ButtonProps {
  label: string;
  onClick: () => void;
  disabled?: boolean;
  children?: React.ReactNode;
}
function Button({ label, onClick, disabled = false }: ButtonProps) {
  return <button onClick={onClick} disabled={disabled}>{label}</button>;
}

// State
const [count, setCount] = useState<number>(0);
const [user, setUser] = useState<User | null>(null);

// Event handlers
const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
  setName(e.target.value);
};
const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
  e.preventDefault();
};
const handleClick = (e: React.MouseEvent<HTMLButtonElement>) => {};
```

---

**27. What are discriminated unions? Give an example.**

A discriminated union uses a common literal field (discriminant) to differentiate between types:

```typescript
interface LoadingState { status: "loading"; }
interface SuccessState { status: "success"; data: string[]; }
interface ErrorState   { status: "error"; error: string; }

type RequestState = LoadingState | SuccessState | ErrorState;

function render(state: RequestState) {
  switch (state.status) {
    case "loading": return <Spinner />;
    case "success": return <List data={state.data} />;  // TS knows data exists
    case "error":   return <Error msg={state.error} />; // TS knows error exists
  }
}
```

---

**28. Explain `as const` and when you'd use it.**

`as const` makes a value deeply readonly and narrows types to their literal values:

```typescript
// Without as const
const colors = ["red", "green", "blue"]; // type: string[]

// With as const
const colors = ["red", "green", "blue"] as const; // type: readonly ["red", "green", "blue"]
type Color = typeof colors[number]; // "red" | "green" | "blue"

const config = {
  api: "https://api.example.com",
  timeout: 5000,
} as const;
// config.api is type "https://api.example.com" (not string)
// config.timeout is type 5000 (not number)
```

Use when you want literal types from arrays or objects, especially for config, constants, and action types.

---

**29. What are mapped types and conditional types?**

```typescript
// Mapped type — transform properties of an existing type
type Readonly<T> = { readonly [K in keyof T]: T[K] };
type Optional<T> = { [K in keyof T]?: T[K] };
type Nullable<T> = { [K in keyof T]: T[K] | null };

// Conditional type — type-level if/else
type IsString<T> = T extends string ? "yes" : "no";
type A = IsString<string>;  // "yes"
type B = IsString<number>;  // "no"

// Practical: extract return type
type ReturnType<T> = T extends (...args: any[]) => infer R ? R : never;
```

---

**30. How do you type a custom hook that returns different things?**

```typescript
// Return a tuple (most common for hooks)
function useToggle(initial: boolean): [boolean, () => void] {
  const [value, setValue] = useState(initial);
  const toggle = useCallback(() => setValue(v => !v), []);
  return [value, toggle];  // typed as tuple, not (boolean | () => void)[]
}

// Return an object (better for many return values)
function useFetch<T>(url: string) {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);
  // ...
  return { data, loading, error };
}

const { data, loading } = useFetch<User[]>("/api/users");
```

Use `as const` on the return or explicitly type the return as a tuple to avoid union-type inference.

---

### React Fundamentals

**31. What is JSX? How does it get compiled?**

JSX is a syntax extension that lets you write HTML-like code in JavaScript. It gets compiled to `React.createElement()` calls (or the new JSX transform in React 17+).

```jsx
// JSX
<div className="card">
  <h1>{title}</h1>
</div>

// Compiled (classic)
React.createElement("div", { className: "card" },
  React.createElement("h1", null, title)
);

// React 17+ new JSX transform (automatic)
import { jsx as _jsx } from "react/jsx-runtime";
_jsx("div", { className: "card", children: _jsx("h1", { children: title }) });
```

---

**32. What is the Virtual DOM? How does React use it?**

The Virtual DOM is a lightweight JavaScript representation of the real DOM. When state changes:

1. React creates a **new Virtual DOM tree**
2. **Diffs** it against the previous Virtual DOM (reconciliation)
3. Calculates the **minimal set of changes** needed
4. **Batches and applies** those changes to the real DOM

This is faster than directly manipulating the DOM because DOM operations are expensive, and React minimizes them by batching updates.

---

**33. Explain the difference between functional and class components.**

```jsx
// Functional (modern)
function Greeting({ name }) {
  const [count, setCount] = useState(0);
  useEffect(() => { document.title = name; }, [name]);
  return <h1>Hello, {name}</h1>;
}

// Class (legacy)
class Greeting extends React.Component {
  state = { count: 0 };
  componentDidMount() { document.title = this.props.name; }
  render() { return <h1>Hello, {this.props.name}</h1>; }
}
```

Functional components are simpler, use hooks for state/lifecycle, are easier to test, and are the recommended approach since React 16.8.

---

**34. What are props? Can a child modify its props?**

Props are read-only data passed from parent to child. A child **cannot** modify its props — they flow one way (top-down).

```jsx
function Parent() {
  return <Child name="Alice" />;
}

function Child({ name }) {
  // name = "Bob";  // props are read-only, this is an anti-pattern
  return <p>{name}</p>;
}
```

If a child needs to communicate upward, the parent passes a **callback function** as a prop.

---

**35. Explain controlled vs uncontrolled components.**

**Controlled** — React state is the single source of truth. Every input change goes through state.
```jsx
function Controlled() {
  const [value, setValue] = useState("");
  return <input value={value} onChange={(e) => setValue(e.target.value)} />;
}
```

**Uncontrolled** — DOM holds the state. Use refs to read values.
```jsx
function Uncontrolled() {
  const inputRef = useRef();
  const handleSubmit = () => console.log(inputRef.current.value);
  return <input ref={inputRef} defaultValue="" />;
}
```

Use controlled for most cases (validation, conditional disabling). Use uncontrolled for simple forms or integrating non-React libraries.

---

**36. Why are keys important in lists? What happens if you use index as a key?**

Keys help React identify which items changed, were added, or removed during reconciliation.

```jsx
// Good — stable, unique identifier
{users.map(user => <UserCard key={user.id} user={user} />)}

// Bad — index can cause bugs
{users.map((user, index) => <UserCard key={index} user={user} />)}
```

Index as key fails when items are reordered, inserted, or deleted — React may reuse the wrong component instance, causing stale state or incorrect rendering.

---

**37. What is the difference between `state` and `props`?**

| Feature | Props | State |
|---------|-------|-------|
| Owned by | Parent | Component itself |
| Mutable | No (read-only) | Yes (via setter) |
| Direction | Top-down | Local |
| Triggers re-render | When parent re-renders with new props | When setter is called |

Props are inputs from the outside. State is internal data managed by the component.

---

**38. What are fragments? When would you use them?**

Fragments let you group multiple elements without adding an extra DOM node:

```jsx
// Without fragment — adds unnecessary <div>
return (
  <div>
    <h1>Title</h1>
    <p>Content</p>
  </div>
);

// With fragment — no extra DOM node
return (
  <>
    <h1>Title</h1>
    <p>Content</p>
  </>
);

// With key (needed in lists)
{items.map(item => (
  <React.Fragment key={item.id}>
    <dt>{item.term}</dt>
    <dd>{item.definition}</dd>
  </React.Fragment>
))}
```

---

**39. What are React portals? Give a use case.**

Portals render children into a DOM node outside the parent component's DOM hierarchy, while maintaining the React event bubbling.

```jsx
import { createPortal } from "react-dom";

function Modal({ children, onClose }) {
  return createPortal(
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content">{children}</div>
    </div>,
    document.getElementById("modal-root") // renders here, not in parent's DOM
  );
}
```

Use cases: modals, tooltips, dropdowns, toasts — anything that needs to break out of `overflow: hidden` or `z-index` stacking contexts.

---

**40. What is React Strict Mode? What does it do in development?**

Strict Mode is a development-only tool that helps find potential problems:

```jsx
<React.StrictMode>
  <App />
</React.StrictMode>
```

It does:
- **Double-invokes** render functions, state initializers, and effects to catch impure renders
- Warns about deprecated lifecycle methods
- Warns about legacy string refs
- Detects unexpected side effects

It has **no effect in production** — zero performance cost.

---

**41. Explain the component lifecycle in terms of hooks.**

| Lifecycle phase | Class method | Hook equivalent |
|----------------|-------------|-----------------|
| Mount | `componentDidMount` | `useEffect(() => {}, [])` |
| Update | `componentDidUpdate` | `useEffect(() => {}, [deps])` |
| Unmount | `componentWillUnmount` | `useEffect(() => { return () => cleanup; }, [])` |
| Should update | `shouldComponentUpdate` | `React.memo()` |
| Error | `componentDidCatch` | No hook (use class ErrorBoundary) |

---

**42. What is the difference between `createElement` and JSX?**

They produce the same result. JSX is syntactic sugar that gets compiled to `createElement`:

```jsx
// JSX
<Button color="blue" onClick={handleClick}>Click me</Button>

// createElement (what JSX compiles to)
React.createElement(Button, { color: "blue", onClick: handleClick }, "Click me");
```

JSX is more readable. You'd use `createElement` directly only in rare cases (dynamic component creation, no JSX transformer).

---

### React Hooks

**43. Explain `useState`. What happens when you call the setter function?**

`useState` declares a state variable. Calling the setter:
1. Schedules a re-render (doesn't update immediately)
2. On re-render, `useState` returns the new value

```jsx
const [count, setCount] = useState(0);

setCount(5);           // direct value
setCount(prev => prev + 1); // functional update (use when depending on previous state)

// Lazy initialization (runs only on first render)
const [data, setData] = useState(() => expensiveComputation());
```

State updates are **batched** in React 18+ — multiple `setState` calls in the same event handler result in a single re-render.

---

**44. How does React batch state updates?**

React 18 automatically batches all state updates, even in async contexts:

```jsx
function handleClick() {
  setCount(c => c + 1);
  setFlag(f => !f);
  setName("Alice");
  // Only ONE re-render for all three updates (batched)
}

// Even in async code (new in React 18)
async function handleFetch() {
  const data = await fetch("/api");
  setLoading(false);
  setData(data);
  // Still batched — one re-render
}

// To force immediate re-render (rare)
import { flushSync } from "react-dom";
flushSync(() => setCount(c => c + 1)); // re-renders immediately
```

---

**45. Explain `useEffect`. What is the cleanup function for?**

`useEffect` runs side effects after render. The cleanup function runs before the next effect and on unmount.

```jsx
useEffect(() => {
  const subscription = api.subscribe(id);
  return () => {
    subscription.unsubscribe(); // cleanup: prevent memory leaks
  };
}, [id]); // re-runs when id changes
```

| Dependency array | Behavior |
|-----------------|----------|
| `[]` | Run once on mount, cleanup on unmount |
| `[a, b]` | Run when a or b changes |
| (omitted) | Run after every render |

Cleanup use cases: unsubscribing, clearing timers, aborting fetch requests, removing event listeners.

---

**46. What happens if you omit the dependency array in `useEffect`?**

The effect runs **after every single render** (mount + every re-render):

```jsx
useEffect(() => {
  console.log("Runs after EVERY render"); // mount + every re-render
});

// This can cause performance issues or infinite loops:
useEffect(() => {
  setCount(count + 1); // triggers re-render → effect runs again → infinite loop!
});
```

Always provide a dependency array unless you intentionally want the effect to run on every render.

---

**47. What is a stale closure in React? How do you fix it?**

A stale closure captures an old value of state/props because the closure was created during a previous render:

```jsx
function Timer() {
  const [count, setCount] = useState(0);

  useEffect(() => {
    const id = setInterval(() => {
      console.log(count);        // always 0! stale closure
      setCount(count + 1);       // always sets to 1
    }, 1000);
    return () => clearInterval(id);
  }, []); // empty deps = closure captures count=0 forever

  // Fix 1: Use functional update
  useEffect(() => {
    const id = setInterval(() => {
      setCount(prev => prev + 1); // uses latest value
    }, 1000);
    return () => clearInterval(id);
  }, []);

  // Fix 2: Add dependency
  useEffect(() => { /* ... */ }, [count]); // re-creates effect with fresh count

  // Fix 3: Use useRef for mutable value
  const countRef = useRef(count);
  countRef.current = count;
}
```

---

**48. Explain `useContext`. How do you create and consume context?**

Context provides a way to pass data through the component tree without prop drilling:

```jsx
const ThemeContext = createContext("light");

function App() {
  const [theme, setTheme] = useState("dark");
  return (
    <ThemeContext.Provider value={theme}>
      <Page />
    </ThemeContext.Provider>
  );
}

function Button() {
  const theme = useContext(ThemeContext); // "dark"
  return <button className={theme}>Click</button>;
}
```

When the provider's value changes, **all consumers re-render** — even if they only use a portion of the context value.

---

**49. When would you use `useReducer` over `useState`?**

Use `useReducer` when:
- State logic is complex (multiple related fields)
- Next state depends on the previous state
- You have many actions/transitions
- You want to centralize state logic for testing

```jsx
const initialState = { count: 0, step: 1 };

function reducer(state, action) {
  switch (action.type) {
    case "increment": return { ...state, count: state.count + state.step };
    case "decrement": return { ...state, count: state.count - state.step };
    case "setStep":   return { ...state, step: action.payload };
    case "reset":     return initialState;
    default: throw new Error(`Unknown action: ${action.type}`);
  }
}

const [state, dispatch] = useReducer(reducer, initialState);
dispatch({ type: "increment" });
dispatch({ type: "setStep", payload: 5 });
```

---

**50. What is `useMemo`? When should you use it and when should you avoid it?**

`useMemo` caches a computed value between re-renders:

```jsx
const sortedItems = useMemo(
  () => items.sort((a, b) => a.name.localeCompare(b.name)),
  [items]
);
```

**Use when:** expensive calculations, referential equality for objects/arrays passed as props, preventing unnecessary re-renders of memoized children.

**Avoid when:** the computation is cheap, the value changes every render anyway, premature optimization (profile first). `useMemo` itself has overhead (comparison cost + memory).

---

**51. What is `useCallback`? How is it different from `useMemo`?**

`useCallback` caches a **function reference**. `useMemo` caches a **computed value**.

```jsx
// useCallback — memoizes the function itself
const handleClick = useCallback(() => {
  setCount(c => c + 1);
}, []);

// useMemo — memoizes the return value
const doubled = useMemo(() => count * 2, [count]);

// useCallback(fn, deps) is equivalent to useMemo(() => fn, deps)
```

Use `useCallback` when passing callbacks to memoized children (`React.memo`) to prevent unnecessary re-renders.

---

**52. Explain `useRef`. Give two different use cases.**

`useRef` returns a mutable object that persists across renders without causing re-renders:

```jsx
// Use 1: DOM reference
function TextInput() {
  const inputRef = useRef(null);
  const focusInput = () => inputRef.current.focus();
  return <input ref={inputRef} />;
}

// Use 2: Mutable value (like instance variable)
function Timer() {
  const intervalRef = useRef(null);
  const countRef = useRef(0);

  useEffect(() => {
    intervalRef.current = setInterval(() => {
      countRef.current += 1; // no re-render
    }, 1000);
    return () => clearInterval(intervalRef.current);
  }, []);
}
```

Changing `.current` does NOT trigger a re-render — that's the key difference from state.

---

**53. What is `useLayoutEffect`? How is it different from `useEffect`?**

Both run after render, but at different times:

| | `useLayoutEffect` | `useEffect` |
|---|---|---|
| When | After DOM mutation, BEFORE paint | After paint |
| Blocking | Yes (blocks visual update) | No (async) |
| Use for | DOM measurements, preventing flicker | Data fetching, subscriptions, logging |

```jsx
// useLayoutEffect — measure DOM before user sees it
useLayoutEffect(() => {
  const { height } = ref.current.getBoundingClientRect();
  setHeight(height); // re-render before paint, no flicker
}, []);
```

Use `useEffect` by default. Only use `useLayoutEffect` when you need to read/mutate DOM before the browser paints.

---

**54. What is `useTransition`? Give a use case.**

`useTransition` marks state updates as non-urgent, keeping the UI responsive during expensive re-renders:

```jsx
function SearchPage() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [isPending, startTransition] = useTransition();

  const handleChange = (e) => {
    setQuery(e.target.value);              // urgent: update input immediately
    startTransition(() => {
      setResults(filterHugeList(e.target.value)); // non-urgent: can be interrupted
    });
  };

  return (
    <>
      <input value={query} onChange={handleChange} />
      {isPending ? <Spinner /> : <ResultList results={results} />}
    </>
  );
}
```

---

**55. Explain the rules of hooks. Why can't you call hooks inside conditions?**

Two rules:
1. **Only call hooks at the top level** — not inside loops, conditions, or nested functions
2. **Only call hooks from React functions** — function components or custom hooks

```jsx
// BAD — conditional hook
if (isLoggedIn) {
  useEffect(() => { /* ... */ }); // breaks hook order!
}

// GOOD — condition inside hook
useEffect(() => {
  if (isLoggedIn) { /* ... */ }
}, [isLoggedIn]);
```

React relies on the **order** of hook calls to match state to hooks. Conditional hooks would change the call order between renders, corrupting state.

---

**56. How do you create a custom hook? Write one for fetching data.**

```jsx
function useFetch(url) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError(null);

    fetch(url, { signal: controller.signal })
      .then(res => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then(setData)
      .catch(err => {
        if (err.name !== "AbortError") setError(err);
      })
      .finally(() => setLoading(false));

    return () => controller.abort();
  }, [url]);

  return { data, loading, error };
}

// Usage
function UserProfile({ userId }) {
  const { data: user, loading, error } = useFetch(`/api/users/${userId}`);
  if (loading) return <Spinner />;
  if (error) return <Error message={error.message} />;
  return <div>{user.name}</div>;
}
```

---

**57. What is `useSyncExternalStore`? When would you need it?**

`useSyncExternalStore` safely subscribes to external (non-React) stores, ensuring consistent reads during concurrent rendering:

```jsx
import { useSyncExternalStore } from "react";

const store = {
  state: { count: 0 },
  listeners: new Set(),
  subscribe(listener) {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  },
  getSnapshot() { return store.state; },
  increment() {
    store.state = { count: store.state.count + 1 };
    store.listeners.forEach(l => l());
  },
};

function Counter() {
  const state = useSyncExternalStore(store.subscribe, store.getSnapshot);
  return <div>{state.count}</div>;
}
```

Libraries like Zustand and Redux use this internally. You'd use it when integrating with non-React state (browser APIs, third-party stores).

---

### React Advanced Patterns

**58. What is a Higher-Order Component (HOC)? Write one.**

A HOC is a function that takes a component and returns a new enhanced component:

```jsx
function withAuth(WrappedComponent) {
  return function AuthenticatedComponent(props) {
    const { user } = useAuth();
    if (!user) return <Navigate to="/login" />;
    return <WrappedComponent {...props} user={user} />;
  };
}

const ProtectedDashboard = withAuth(Dashboard);

// Usage
<ProtectedDashboard />
```

HOCs were common pre-hooks. Today, custom hooks are preferred, but HOCs still appear in codebases.

---

**59. What is the render props pattern? Give an example.**

A component receives a function as a prop (or children) and calls it to render content:

```jsx
function MouseTracker({ render }) {
  const [pos, setPos] = useState({ x: 0, y: 0 });
  const handleMove = (e) => setPos({ x: e.clientX, y: e.clientY });
  return <div onMouseMove={handleMove}>{render(pos)}</div>;
}

// Usage
<MouseTracker render={({ x, y }) => <p>Mouse: {x}, {y}</p>} />

// Or using children as render prop
<MouseTracker>
  {({ x, y }) => <p>Mouse: {x}, {y}</p>}
</MouseTracker>
```

Like HOCs, render props have been largely replaced by custom hooks.

---

**60. Explain compound components with an example.**

Compound components share implicit state between a parent and its children:

```jsx
const TabsContext = createContext();

function Tabs({ children, defaultIndex = 0 }) {
  const [activeIndex, setActiveIndex] = useState(defaultIndex);
  return (
    <TabsContext.Provider value={{ activeIndex, setActiveIndex }}>
      {children}
    </TabsContext.Provider>
  );
}

function TabList({ children }) {
  return <div role="tablist">{children}</div>;
}

function Tab({ index, children }) {
  const { activeIndex, setActiveIndex } = useContext(TabsContext);
  return (
    <button
      role="tab"
      aria-selected={activeIndex === index}
      onClick={() => setActiveIndex(index)}
    >{children}</button>
  );
}

function TabPanel({ index, children }) {
  const { activeIndex } = useContext(TabsContext);
  return activeIndex === index ? <div>{children}</div> : null;
}

// Usage — flexible, readable API
<Tabs>
  <TabList>
    <Tab index={0}>Tab 1</Tab>
    <Tab index={1}>Tab 2</Tab>
  </TabList>
  <TabPanel index={0}>Content 1</TabPanel>
  <TabPanel index={1}>Content 2</TabPanel>
</Tabs>
```

---

**61. What is the provider pattern?**

The provider pattern wraps a section of the component tree to make shared data available via context:

```jsx
const AuthContext = createContext(null);

function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const login = async (credentials) => { /* ... */ };
  const logout = () => setUser(null);

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

function useAuth() {
  const context = useContext(AuthContext);
  if (!context) throw new Error("useAuth must be used within AuthProvider");
  return context;
}

// Usage
<AuthProvider><App /></AuthProvider>
```

---

**62. What are headless components? Why are they useful?**

Headless components provide **logic and state management** without any UI. The consumer provides the rendering.

```jsx
function useDropdown(items) {
  const [isOpen, setIsOpen] = useState(false);
  const [selected, setSelected] = useState(null);
  const toggle = () => setIsOpen(prev => !prev);
  const select = (item) => { setSelected(item); setIsOpen(false); };
  return { isOpen, selected, toggle, select, items };
}

function MyDropdown() {
  const { isOpen, selected, toggle, select, items } = useDropdown(["A", "B", "C"]);
  return (
    <div>
      <button onClick={toggle}>{selected || "Select..."}</button>
      {isOpen && items.map(item => (
        <div key={item} onClick={() => select(item)}>{item}</div>
      ))}
    </div>
  );
}
```

Libraries like Headless UI, Downshift, and React Aria use this pattern. Benefit: full control over styling and markup while reusing complex logic.

---

**63. What is the container/presentational pattern? Is it still relevant?**

**Container** components handle logic (data fetching, state). **Presentational** components only render UI from props.

```jsx
// Presentational (pure UI)
function UserList({ users, onDelete }) {
  return users.map(u => <UserCard key={u.id} user={u} onDelete={onDelete} />);
}

// Container (logic)
function UserListContainer() {
  const { data: users } = useFetch("/api/users");
  const handleDelete = (id) => { /* ... */ };
  return <UserList users={users} onDelete={handleDelete} />;
}
```

With hooks, the separation is less necessary since logic lives in custom hooks. But the principle of separating logic from presentation is still valuable.

---

**64. How do you implement a polymorphic component in React?**

A polymorphic component lets the consumer control the rendered element:

```tsx
type ButtonProps<T extends React.ElementType = "button"> = {
  as?: T;
  children: React.ReactNode;
} & React.ComponentPropsWithoutRef<T>;

function Button<T extends React.ElementType = "button">({
  as,
  children,
  ...props
}: ButtonProps<T>) {
  const Component = as || "button";
  return <Component {...props}>{children}</Component>;
}

// Usage
<Button>Click me</Button>                    // renders <button>
<Button as="a" href="/home">Home</Button>    // renders <a>
<Button as={Link} to="/about">About</Button> // renders React Router Link
```

---

**65. Explain error boundaries. Can you use them with functional components?**

Error boundaries catch JavaScript errors in their child component tree, log them, and display a fallback UI.

```jsx
class ErrorBoundary extends React.Component {
  state = { hasError: false, error: null };

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    logErrorToService(error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return <h1>Something went wrong.</h1>;
    }
    return this.props.children;
  }
}

// Usage
<ErrorBoundary>
  <MyComponent />
</ErrorBoundary>
```

There is **no hook equivalent** for `componentDidCatch` / `getDerivedStateFromError`. You must use a class component. Libraries like `react-error-boundary` provide a simpler API.

---

### State Management

**66. When would you use Context API vs Redux vs Zustand?**

| Use Case | Solution |
|----------|----------|
| Theme, locale, auth (rarely changes) | Context API |
| Complex global state, many actions | Redux Toolkit |
| Simple global state, minimal boilerplate | Zustand |
| Server state (API data) | TanStack Query |

Context re-renders ALL consumers on any change. Redux/Zustand have selector-based subscriptions (only re-render if selected slice changes).

---

**67. What is prop drilling? How do you solve it?**

Prop drilling is passing props through many intermediate components that don't need them:

```jsx
// Problem: Header and Footer don't use theme, just pass it through
<App theme={theme}>
  <Header theme={theme}>
    <Nav theme={theme}>
      <ThemeToggle theme={theme} />
```

Solutions:
1. **Context API** — best for low-frequency updates (theme, auth)
2. **State management library** (Zustand, Redux) — for complex shared state
3. **Component composition** — pass the component itself instead of data
4. **Children pattern** — render children that already have props

---

**68. Explain Redux Toolkit: slices, reducers, actions.**

```javascript
import { createSlice, configureStore } from "@reduxjs/toolkit";

const counterSlice = createSlice({
  name: "counter",
  initialState: { value: 0 },
  reducers: {
    increment: (state) => { state.value += 1; },     // uses Immer — "mutating" is safe
    decrement: (state) => { state.value -= 1; },
    addBy: (state, action) => { state.value += action.payload; },
  },
});

export const { increment, decrement, addBy } = counterSlice.actions;

const store = configureStore({
  reducer: { counter: counterSlice.reducer },
});

// In component
const count = useSelector(state => state.counter.value);
const dispatch = useDispatch();
dispatch(increment());
dispatch(addBy(5));
```

---

**69. What is `createAsyncThunk`? How does it handle loading/error states?**

```javascript
const fetchUsers = createAsyncThunk("users/fetch", async (_, { rejectWithValue }) => {
  try {
    const res = await fetch("/api/users");
    return await res.json();
  } catch (err) {
    return rejectWithValue(err.message);
  }
});

const usersSlice = createSlice({
  name: "users",
  initialState: { data: [], loading: false, error: null },
  extraReducers: (builder) => {
    builder
      .addCase(fetchUsers.pending, (state) => { state.loading = true; state.error = null; })
      .addCase(fetchUsers.fulfilled, (state, action) => { state.loading = false; state.data = action.payload; })
      .addCase(fetchUsers.rejected, (state, action) => { state.loading = false; state.error = action.payload; });
  },
});

// In component
dispatch(fetchUsers());
```

---

**70. What is RTK Query? How is it different from React Query?**

Both handle server state caching, but:

| Feature | RTK Query | React Query (TanStack) |
|---------|-----------|----------------------|
| Part of | Redux Toolkit | Standalone |
| Store | Uses Redux store | Own cache |
| Code generation | `createApi` generates hooks | Manual query functions |
| DevTools | Redux DevTools | React Query DevTools |
| Bundle size | Larger (includes Redux) | Smaller |

RTK Query is ideal when you're already using Redux. React Query is better as a standalone solution.

---

**71. Explain TanStack Query: queries, mutations, cache invalidation.**

```jsx
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";

// Query — fetching data
function Users() {
  const { data, isLoading, error } = useQuery({
    queryKey: ["users"],
    queryFn: () => fetch("/api/users").then(res => res.json()),
    staleTime: 5 * 60 * 1000, // data is "fresh" for 5 minutes
  });
}

// Mutation — modifying data
function CreateUser() {
  const queryClient = useQueryClient();
  const mutation = useMutation({
    mutationFn: (newUser) => fetch("/api/users", { method: "POST", body: JSON.stringify(newUser) }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["users"] }); // refetch users list
    },
  });
  mutation.mutate({ name: "Alice" });
}
```

---

**72. What is the difference between server state and client state?**

| | Server State | Client State |
|---|---|---|
| Source | Remote (API/DB) | Local (browser) |
| Ownership | Backend | Frontend |
| Sync | Needs fetching, caching, revalidation | Immediately available |
| Examples | User data, products, orders | UI state, form inputs, theme |
| Tools | TanStack Query, SWR, RTK Query | useState, Zustand, Redux |

Treating them differently simplifies your app — use TanStack Query for server state, local state management for client state.

---

**73. What is Zustand? How does it compare to Redux?**

```javascript
import { create } from "zustand";

const useStore = create((set) => ({
  count: 0,
  increment: () => set((state) => ({ count: state.count + 1 })),
  reset: () => set({ count: 0 }),
}));

// In component — no Provider needed!
function Counter() {
  const count = useStore((state) => state.count);
  const increment = useStore((state) => state.increment);
  return <button onClick={increment}>{count}</button>;
}
```

| Feature | Zustand | Redux Toolkit |
|---------|---------|---------------|
| Boilerplate | Minimal | More (slices, store, provider) |
| Provider | Not needed | Required |
| DevTools | Plugin | Built-in |
| Middleware | Simple plugin system | Built-in (thunk, etc.) |
| Bundle size | ~1KB | ~11KB |
| Learning curve | Very easy | Moderate |

---

**74. How does Context API affect performance? How do you optimize it?**

When a context value changes, **every consumer re-renders**, even if they only use a portion of the value.

```jsx
// Problem: updating theme re-renders components that only need user
const AppContext = createContext();
<AppContext.Provider value={{ user, theme }}> // every change re-renders all consumers

// Fix 1: Split contexts
<UserContext.Provider value={user}>
  <ThemeContext.Provider value={theme}>

// Fix 2: Memoize the value
const value = useMemo(() => ({ user, theme }), [user, theme]);

// Fix 3: Use useMemo in consumers
function UserName() {
  const { user } = useContext(AppContext);
  return useMemo(() => <p>{user.name}</p>, [user.name]);
}
```

---

**75. What is atomic state management (Jotai/Recoil)?**

Atomic state management breaks global state into independent **atoms** (small, isolated pieces). Components subscribe only to the atoms they need.

```jsx
import { atom, useAtom } from "jotai";

const countAtom = atom(0);
const doubledAtom = atom((get) => get(countAtom) * 2); // derived atom

function Counter() {
  const [count, setCount] = useAtom(countAtom);
  return <button onClick={() => setCount(c => c + 1)}>{count}</button>;
}

function Display() {
  const [doubled] = useAtom(doubledAtom);
  return <p>Doubled: {doubled}</p>;
}
```

Benefits: fine-grained re-renders (only components using a changed atom re-render), no provider boilerplate, composable derived state.

---

### React Performance

**76. What causes a React component to re-render?**

1. **State change** — `setState`/`dispatch` is called
2. **Parent re-renders** — child re-renders even if props haven't changed (unless memoized)
3. **Context change** — provider value changes
4. **Force update** — `forceUpdate()` (class) or key change

A re-render does NOT mean a DOM update — React's diffing may find no changes to commit.

---

**77. How does `React.memo` work? When would you use it?**

`React.memo` wraps a component to skip re-rendering if props haven't changed (shallow comparison):

```jsx
const ExpensiveList = React.memo(function ExpensiveList({ items }) {
  return items.map(item => <Item key={item.id} {...item} />);
});

// Custom comparator
const MemoizedComponent = React.memo(MyComponent, (prevProps, nextProps) => {
  return prevProps.id === nextProps.id; // return true to SKIP re-render
});
```

Use when: component renders often with same props, rendering is expensive, parent re-renders frequently. Don't use everywhere — the comparison itself has a cost.

---

**78. What is the React Profiler? How do you use it?**

React DevTools Profiler records renders and helps identify performance bottlenecks:

1. Open React DevTools → Profiler tab
2. Click "Record" and interact with your app
3. Stop recording and analyze the flamegraph

It shows: which components rendered, why they rendered, how long each render took. Look for components that render often with the same props (candidates for `React.memo`).

```jsx
// Programmatic profiler
<Profiler id="Sidebar" onRender={(id, phase, actualDuration) => {
  console.log(`${id} ${phase} took ${actualDuration}ms`);
}}>
  <Sidebar />
</Profiler>
```

---

**79. Explain code splitting with `React.lazy` and `Suspense`.**

Code splitting loads components on demand instead of bundling everything upfront:

```jsx
const Dashboard = React.lazy(() => import("./Dashboard"));
const Settings = React.lazy(() => import("./Settings"));

function App() {
  return (
    <Suspense fallback={<Spinner />}>
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/settings" element={<Settings />} />
      </Routes>
    </Suspense>
  );
}
```

`React.lazy` dynamically imports the component. `Suspense` shows a fallback while the chunk loads. This reduces initial bundle size significantly.

---

**80. What is virtualization? When would you use it?**

Virtualization only renders items visible in the viewport, not the entire list:

```jsx
import { FixedSizeList } from "react-window";

function VirtualList({ items }) {
  return (
    <FixedSizeList height={600} width={300} itemCount={items.length} itemSize={50}>
      {({ index, style }) => (
        <div style={style}>{items[index].name}</div>
      )}
    </FixedSizeList>
  );
}
```

Use when rendering **hundreds or thousands** of items (tables, lists, feeds). Libraries: `react-window` (lightweight), `react-virtuoso` (feature-rich), TanStack Virtual.

---

**81. How do you avoid creating new object/function references on every render?**

```jsx
// BAD — new object every render
<Child style={{ color: "red" }} />
<Child onClick={() => handleClick(id)} />

// GOOD — stable references
const style = useMemo(() => ({ color: "red" }), []);
const handleClickMemo = useCallback(() => handleClick(id), [id]);
<Child style={style} />
<Child onClick={handleClickMemo} />

// Or define outside component if static
const style = { color: "red" };
function Parent() {
  return <Child style={style} />;
}
```

---

**82. What is tree shaking? How do you ensure your code is tree-shakeable?**

Tree shaking removes unused code from the final bundle. Bundlers analyze ES module `import`/`export` to determine what's actually used.

To ensure tree shaking works:
- Use **ES modules** (`import`/`export`), not CommonJS (`require`)
- Avoid side effects in modules (or mark `"sideEffects": false` in package.json)
- Use named imports: `import { map } from "lodash-es"` (not `import _ from "lodash"`)
- Don't re-export everything: `export * from "./utils"` can prevent tree shaking

---

**83. How do you analyze bundle size?**

```bash
# Webpack
npx webpack-bundle-analyzer dist/stats.json

# Vite
npx vite-bundle-visualizer

# General
npx source-map-explorer dist/main.js
```

Look for: large dependencies you can replace (moment.js → date-fns), duplicate packages, code that should be lazy-loaded, unused exports.

---

**84. What is `useDeferredValue`? How does it differ from `useTransition`?**

Both are for concurrent features, but used differently:

```jsx
// useDeferredValue — defer a VALUE
function Search({ query }) {
  const deferredQuery = useDeferredValue(query);
  const results = useMemo(() => filterHugeList(deferredQuery), [deferredQuery]);
  return <List results={results} />;
}

// useTransition — defer a STATE UPDATE
function Search() {
  const [query, setQuery] = useState("");
  const [isPending, startTransition] = useTransition();
  const handleChange = (e) => {
    setQuery(e.target.value);                  // urgent
    startTransition(() => setResults(filter(e.target.value))); // deferred
  };
}
```

`useTransition`: when you control the state update. `useDeferredValue`: when you receive a value (e.g., from props) and can't control when it changes.

---

**85. Explain reconciliation. What is React Fiber?**

**Reconciliation** is React's algorithm for diffing old and new Virtual DOM trees to determine minimal DOM updates. Key heuristics:
1. Different element types → tear down and rebuild
2. Same type → update props and recurse on children
3. Keys help match children in lists

**React Fiber** (React 16+) is the reimplemented reconciliation engine. It breaks rendering into small units of work that can be:
- **Paused** and resumed later
- **Prioritized** (urgent vs non-urgent updates)
- **Aborted** if no longer needed

This enables concurrent features like `useTransition` and `Suspense`.

---

### React Router

**86. How do you set up basic routing in React Router v6?**

```jsx
import { BrowserRouter, Routes, Route } from "react-router-dom";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/users/:id" element={<UserProfile />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </BrowserRouter>
  );
}
```

---

**87. Explain nested routes and the `Outlet` component.**

```jsx
<Routes>
  <Route path="/dashboard" element={<DashboardLayout />}>
    <Route index element={<Overview />} />         {/* /dashboard */}
    <Route path="settings" element={<Settings />} /> {/* /dashboard/settings */}
    <Route path="profile" element={<Profile />} />   {/* /dashboard/profile */}
  </Route>
</Routes>

function DashboardLayout() {
  return (
    <div>
      <Sidebar />
      <Outlet />  {/* child route renders here */}
    </div>
  );
}
```

---

**88. How do you implement protected/private routes?**

```jsx
function ProtectedRoute({ children }) {
  const { user } = useAuth();
  if (!user) return <Navigate to="/login" replace />;
  return children;
}

<Routes>
  <Route path="/login" element={<Login />} />
  <Route path="/dashboard" element={
    <ProtectedRoute><Dashboard /></ProtectedRoute>
  } />
</Routes>

// Or as a layout route
<Route element={<ProtectedRoute />}>
  <Route path="/dashboard" element={<Dashboard />} />
  <Route path="/settings" element={<Settings />} />
</Route>
```

---

**89. What is the difference between `useNavigate` and `<Navigate>`?**

- `useNavigate` — hook for programmatic navigation (in event handlers, effects)
- `<Navigate>` — component for declarative redirects (in JSX)

```jsx
// useNavigate — imperative
function LoginForm() {
  const navigate = useNavigate();
  const handleSubmit = () => {
    login().then(() => navigate("/dashboard", { replace: true }));
  };
}

// <Navigate> — declarative
function ProtectedRoute({ children }) {
  const { user } = useAuth();
  if (!user) return <Navigate to="/login" replace />;
  return children;
}
```

---

**90. How do you read URL params and query parameters?**

```jsx
// URL params: /users/:id
import { useParams } from "react-router-dom";
function UserProfile() {
  const { id } = useParams(); // { id: "42" }
}

// Query parameters: /search?q=react&page=2
import { useSearchParams } from "react-router-dom";
function Search() {
  const [searchParams, setSearchParams] = useSearchParams();
  const query = searchParams.get("q");     // "react"
  const page = searchParams.get("page");   // "2"

  setSearchParams({ q: "vue", page: "1" }); // update query string
}
```

---

**91. How do you implement lazy loading for routes?**

```jsx
const Dashboard = React.lazy(() => import("./pages/Dashboard"));
const Settings = React.lazy(() => import("./pages/Settings"));

<Suspense fallback={<Loading />}>
  <Routes>
    <Route path="/dashboard" element={<Dashboard />} />
    <Route path="/settings" element={<Settings />} />
  </Routes>
</Suspense>
```

Each route's code is only downloaded when the user navigates to it.

---

**92. What are loaders and actions in React Router v6.4+?**

Loaders fetch data before a route renders. Actions handle form submissions / mutations:

```jsx
const router = createBrowserRouter([
  {
    path: "/users/:id",
    loader: async ({ params }) => {
      return fetch(`/api/users/${params.id}`);
    },
    action: async ({ request }) => {
      const formData = await request.formData();
      return fetch("/api/users", { method: "POST", body: formData });
    },
    element: <UserProfile />,
  },
]);

function UserProfile() {
  const user = useLoaderData();  // data from loader
  return <div>{user.name}</div>;
}
```

---

**93. How do you handle 404 pages?**

```jsx
<Routes>
  <Route path="/" element={<Home />} />
  <Route path="/about" element={<About />} />
  <Route path="*" element={<NotFound />} />  {/* catch-all */}
</Routes>

function NotFound() {
  return (
    <div>
      <h1>404 — Page Not Found</h1>
      <Link to="/">Go Home</Link>
    </div>
  );
}
```

---

### Styling

**94. What are CSS Modules? How do they prevent naming conflicts?**

CSS Modules scope class names locally by generating unique names at build time:

```css
/* Button.module.css */
.primary { background: blue; }
```

```jsx
import styles from "./Button.module.css";
<button className={styles.primary}>Click</button>
// Renders: <button class="Button_primary_x3k2f">
```

Each class name becomes unique (`Button_primary_x3k2f`), preventing global conflicts.

---

**95. Compare CSS-in-JS (styled-components) vs Tailwind CSS vs CSS Modules.**

| Feature | CSS Modules | styled-components | Tailwind CSS |
|---------|-------------|-------------------|-------------|
| Scoping | Local by default | Local by default | Global utilities |
| Runtime cost | None | JS runtime overhead | None |
| Bundle | Separate CSS files | In JS bundle | Purged CSS file |
| Dynamic styles | Class switching | Props-based | Class switching |
| Learning curve | Low (just CSS) | Moderate | Moderate (utility classes) |
| Colocation | Separate file | In component file | In JSX |

---

**96. How do you implement dark mode/theming in React?**

```jsx
const ThemeContext = createContext();

function ThemeProvider({ children }) {
  const [theme, setTheme] = useState(() =>
    localStorage.getItem("theme") || "light"
  );

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("theme", theme);
  }, [theme]);

  const toggle = () => setTheme(t => t === "light" ? "dark" : "light");

  return (
    <ThemeContext.Provider value={{ theme, toggle }}>
      {children}
    </ThemeContext.Provider>
  );
}
```

```css
[data-theme="light"] { --bg: white; --text: black; }
[data-theme="dark"]  { --bg: #1a1a1a; --text: white; }
body { background: var(--bg); color: var(--text); }
```

---

**97. How do you handle responsive design in a React application?**

1. **CSS Media Queries** — most common, no JS needed
2. **Custom hook** for JS-based responsive logic:
```jsx
function useMediaQuery(query) {
  const [matches, setMatches] = useState(() => window.matchMedia(query).matches);
  useEffect(() => {
    const mql = window.matchMedia(query);
    const handler = (e) => setMatches(e.matches);
    mql.addEventListener("change", handler);
    return () => mql.removeEventListener("change", handler);
  }, [query]);
  return matches;
}

const isMobile = useMediaQuery("(max-width: 768px)");
```
3. **Tailwind CSS** responsive prefixes: `md:flex lg:grid`
4. **Container queries** for component-level responsiveness

---

**98. What are the pros and cons of inline styles in React?**

```jsx
<div style={{ backgroundColor: "blue", padding: 16 }}>
```

**Pros:** Dynamic styles based on state/props, no class name conflicts, colocated with component.

**Cons:** No pseudo-selectors (`:hover`, `:focus`), no media queries, no animations/keyframes, no CSS caching (styles in JS bundle), camelCase instead of kebab-case, harder to maintain at scale.

Use inline styles for truly dynamic values (e.g., positioning). Use CSS/classes for everything else.

---

### Forms & Validation

**99. How do you handle forms in React without a library?**

```jsx
function ContactForm() {
  const [form, setForm] = useState({ name: "", email: "" });
  const [errors, setErrors] = useState({});

  const validate = () => {
    const errs = {};
    if (!form.name) errs.name = "Name is required";
    if (!form.email.includes("@")) errs.email = "Invalid email";
    setErrors(errs);
    return Object.keys(errs).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validate()) {
      console.log("Submit:", form);
    }
  };

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="name" value={form.name} onChange={handleChange} />
      {errors.name && <span>{errors.name}</span>}
      <input name="email" value={form.email} onChange={handleChange} />
      {errors.email && <span>{errors.email}</span>}
      <button type="submit">Submit</button>
    </form>
  );
}
```

---

**100. Explain React Hook Form: `register`, `handleSubmit`, validation.**

```jsx
import { useForm } from "react-hook-form";

function Form() {
  const { register, handleSubmit, formState: { errors } } = useForm();

  const onSubmit = (data) => console.log(data);

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register("name", { required: "Name is required", minLength: 2 })} />
      {errors.name && <span>{errors.name.message}</span>}

      <input {...register("email", {
        required: "Email is required",
        pattern: { value: /\S+@\S+/, message: "Invalid email" }
      })} />
      {errors.email && <span>{errors.email.message}</span>}

      <button type="submit">Submit</button>
    </form>
  );
}
```

React Hook Form uses uncontrolled components internally for better performance (fewer re-renders).

---

**101. How do you integrate Zod or Yup with React Hook Form?**

```jsx
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";

const schema = z.object({
  name: z.string().min(2, "Name must be at least 2 characters"),
  email: z.string().email("Invalid email"),
  age: z.number().min(18, "Must be 18+"),
});

function Form() {
  const { register, handleSubmit, formState: { errors } } = useForm({
    resolver: zodResolver(schema),
  });

  return (
    <form onSubmit={handleSubmit(console.log)}>
      <input {...register("name")} />
      {errors.name && <span>{errors.name.message}</span>}
    </form>
  );
}
```

---

**102. How do you build a multi-step form?**

```jsx
function MultiStepForm() {
  const [step, setStep] = useState(1);
  const [formData, setFormData] = useState({});

  const next = (data) => {
    setFormData({ ...formData, ...data });
    setStep(s => s + 1);
  };
  const back = () => setStep(s => s - 1);

  switch (step) {
    case 1: return <PersonalInfo onNext={next} defaultValues={formData} />;
    case 2: return <AddressInfo onNext={next} onBack={back} defaultValues={formData} />;
    case 3: return <Review data={formData} onBack={back} onSubmit={submit} />;
  }
}
```

Each step is its own form. Data is aggregated in the parent. Each step validates its own fields.

---

**103. How do you handle file uploads in React?**

```jsx
function FileUpload() {
  const [file, setFile] = useState(null);
  const [progress, setProgress] = useState(0);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    const xhr = new XMLHttpRequest();
    xhr.upload.onprogress = (e) => setProgress(Math.round((e.loaded / e.total) * 100));
    xhr.open("POST", "/api/upload");
    xhr.send(formData);
  };

  return (
    <div>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Upload</button>
      <progress value={progress} max={100} />
    </div>
  );
}
```

---

**104. How do you implement a debounced search input?**

```jsx
function DebouncedSearch() {
  const [query, setQuery] = useState("");
  const [debouncedQuery, setDebouncedQuery] = useState("");

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedQuery(query), 300);
    return () => clearTimeout(timer);
  }, [query]);

  const { data } = useFetch(`/api/search?q=${debouncedQuery}`);

  return <input value={query} onChange={(e) => setQuery(e.target.value)} />;
}

// Or as a custom hook
function useDebounce(value, delay) {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);
  return debounced;
}
```

---

### API Integration

**105. How do you fetch data in React? Compare `useEffect` + `fetch` vs React Query.**

```jsx
// useEffect + fetch (manual)
function Users() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  useEffect(() => {
    fetch("/api/users").then(res => res.json()).then(setUsers).finally(() => setLoading(false));
  }, []);
}

// React Query (batteries included)
function Users() {
  const { data: users, isLoading } = useQuery({
    queryKey: ["users"],
    queryFn: () => fetch("/api/users").then(res => res.json()),
  });
}
```

React Query gives you: caching, background refetching, deduplication, retry, pagination, optimistic updates, devtools — all without manual state management.

---

**106. How do you handle loading, error, and success states for API calls?**

```jsx
function UserProfile({ id }) {
  const { data, isLoading, isError, error } = useQuery({
    queryKey: ["user", id],
    queryFn: () => fetchUser(id),
  });

  if (isLoading) return <Skeleton />;
  if (isError) return <ErrorMessage error={error} />;
  return <div>{data.name}</div>;
}

// Manual approach
const [state, setState] = useState({ data: null, loading: true, error: null });
```

---

**107. What is TanStack Query's caching mechanism? How does stale time work?**

TanStack Query caches data by `queryKey`. Two key settings:

- **`staleTime`** — how long data is "fresh" (won't refetch). Default: 0 (always stale).
- **`gcTime`** (was `cacheTime`) — how long unused cache stays in memory. Default: 5 minutes.

```
staleTime: 5min    gcTime: 10min

[Fetch] → Cache is FRESH for 5min (no refetch on mount)
         → After 5min, cache is STALE (refetch on next mount/focus)
         → After 10min unused, cache is GARBAGE COLLECTED
```

---

**108. How do you implement optimistic updates?**

```jsx
const mutation = useMutation({
  mutationFn: updateTodo,
  onMutate: async (newTodo) => {
    await queryClient.cancelQueries({ queryKey: ["todos"] });
    const previous = queryClient.getQueryData(["todos"]);
    queryClient.setQueryData(["todos"], (old) =>
      old.map(t => t.id === newTodo.id ? { ...t, ...newTodo } : t)
    );
    return { previous };
  },
  onError: (err, newTodo, context) => {
    queryClient.setQueryData(["todos"], context.previous); // rollback
  },
  onSettled: () => {
    queryClient.invalidateQueries({ queryKey: ["todos"] }); // refetch to confirm
  },
});
```

Update the UI immediately, rollback on error, refetch to confirm.

---

**109. How do you cancel an API request in React?**

```jsx
useEffect(() => {
  const controller = new AbortController();

  fetch("/api/data", { signal: controller.signal })
    .then(res => res.json())
    .then(setData)
    .catch(err => {
      if (err.name !== "AbortError") setError(err);
    });

  return () => controller.abort(); // cancel on unmount or deps change
}, [id]);

// With axios
useEffect(() => {
  const source = axios.CancelToken.source();
  axios.get("/api/data", { cancelToken: source.token });
  return () => source.cancel();
}, []);
```

---

**110. How do you implement infinite scroll pagination?**

```jsx
import { useInfiniteQuery } from "@tanstack/react-query";
import { useInView } from "react-intersection-observer";

function Feed() {
  const { data, fetchNextPage, hasNextPage, isFetchingNextPage } = useInfiniteQuery({
    queryKey: ["posts"],
    queryFn: ({ pageParam = 1 }) => fetchPosts(pageParam),
    getNextPageParam: (lastPage) => lastPage.nextCursor,
  });

  const { ref, inView } = useInView();
  useEffect(() => { if (inView && hasNextPage) fetchNextPage(); }, [inView]);

  return (
    <div>
      {data?.pages.flatMap(page => page.items.map(post => <Post key={post.id} {...post} />))}
      <div ref={ref}>{isFetchingNextPage && <Spinner />}</div>
    </div>
  );
}
```

---

**111. How do you handle authentication tokens (interceptors, refresh flow)?**

```javascript
const api = axios.create({ baseURL: "/api" });

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("accessToken");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      const newToken = await refreshToken();
      localStorage.setItem("accessToken", newToken);
      error.config.headers.Authorization = `Bearer ${newToken}`;
      return api(error.config); // retry original request
    }
    return Promise.reject(error);
  }
);
```

---

**112. What is SWR? How does stale-while-revalidate work?**

SWR (by Vercel) implements the HTTP `stale-while-revalidate` caching strategy:

1. Return data from cache (stale) immediately
2. Send a fetch request (revalidate) in the background
3. Update with fresh data when it arrives

```jsx
import useSWR from "swr";

function Profile() {
  const { data, error, isLoading } = useSWR("/api/user", fetcher);
}
```

Similar to TanStack Query but simpler API. TanStack Query has more features (mutations, infinite queries, devtools).

---

### Testing

**113. What is the testing philosophy of React Testing Library?**

"Test how users interact with your app, not implementation details."

- Query by **role**, **text**, **label** — not by class names or component internals
- Fire events like a user would (click, type, submit)
- Assert on what the user **sees**, not component state
- Avoid testing implementation: no checking state values, no shallow rendering

```jsx
// Good: tests behavior
expect(screen.getByRole("button", { name: "Submit" })).toBeDisabled();

// Bad: tests implementation
expect(component.state.isSubmitting).toBe(true);
```

---

**114. Explain the difference between `getByRole`, `getByText`, and `getByTestId`. Which should you prefer?**

Priority order (per RTL docs):
1. `getByRole` — accessible roles (button, heading, textbox). **Preferred.**
2. `getByLabelText` — form elements by label. Great for forms.
3. `getByPlaceholderText` — if no label available.
4. `getByText` — non-interactive elements by visible text.
5. `getByDisplayValue` — current value of form elements.
6. `getByAltText` — images.
7. `getByTitle` — title attribute.
8. `getByTestId` — **last resort** when no semantic query works.

```jsx
screen.getByRole("button", { name: "Submit" });  // best
screen.getByText("Welcome");                      // good
screen.getByTestId("custom-element");             // last resort
```

---

**115. How do you test a component that fetches data from an API?**

```jsx
import { rest } from "msw";
import { setupServer } from "msw/node";

const server = setupServer(
  rest.get("/api/users", (req, res, ctx) => {
    return res(ctx.json([{ id: 1, name: "Alice" }]));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

test("displays users", async () => {
  render(<UserList />);
  expect(screen.getByText("Loading...")).toBeInTheDocument();
  expect(await screen.findByText("Alice")).toBeInTheDocument();
});

test("handles error", async () => {
  server.use(rest.get("/api/users", (req, res, ctx) => res(ctx.status(500))));
  render(<UserList />);
  expect(await screen.findByText("Error")).toBeInTheDocument();
});
```

---

**116. How do you test user interactions (clicks, typing, form submission)?**

```jsx
import userEvent from "@testing-library/user-event";

test("form submission", async () => {
  const user = userEvent.setup();
  const onSubmit = jest.fn();
  render(<ContactForm onSubmit={onSubmit} />);

  await user.type(screen.getByLabelText("Name"), "Alice");
  await user.type(screen.getByLabelText("Email"), "alice@test.com");
  await user.click(screen.getByRole("button", { name: "Submit" }));

  expect(onSubmit).toHaveBeenCalledWith({ name: "Alice", email: "alice@test.com" });
});
```

---

**117. What is `msw` (Mock Service Worker)? How do you use it?**

MSW intercepts HTTP requests at the network level, providing realistic API mocking without modifying application code:

```javascript
import { http, HttpResponse } from "msw";
import { setupServer } from "msw/node";

const handlers = [
  http.get("/api/users", () => {
    return HttpResponse.json([{ id: 1, name: "Alice" }]);
  }),
  http.post("/api/users", async ({ request }) => {
    const body = await request.json();
    return HttpResponse.json({ id: 2, ...body }, { status: 201 });
  }),
];

const server = setupServer(...handlers);
```

Works for both tests (node) and development (browser via service worker).

---

**118. How do you test a custom hook?**

```jsx
import { renderHook, act } from "@testing-library/react";

function useCounter(initial = 0) {
  const [count, setCount] = useState(initial);
  const increment = () => setCount(c => c + 1);
  return { count, increment };
}

test("useCounter", () => {
  const { result } = renderHook(() => useCounter(10));

  expect(result.current.count).toBe(10);

  act(() => { result.current.increment(); });

  expect(result.current.count).toBe(11);
});
```

---

**119. How do you test components that use context?**

Wrap the component in the provider during rendering:

```jsx
function renderWithAuth(ui, { user = null } = {}) {
  return render(
    <AuthContext.Provider value={{ user }}>
      {ui}
    </AuthContext.Provider>
  );
}

test("shows user name when logged in", () => {
  renderWithAuth(<Profile />, { user: { name: "Alice" } });
  expect(screen.getByText("Alice")).toBeInTheDocument();
});

test("shows login prompt when logged out", () => {
  renderWithAuth(<Profile />);
  expect(screen.getByText("Please log in")).toBeInTheDocument();
});
```

---

**120. What is snapshot testing? When is it useful and when is it not?**

Snapshot testing captures the rendered output and compares it against a stored snapshot:

```jsx
test("renders correctly", () => {
  const { container } = render(<Button label="Click" />);
  expect(container).toMatchSnapshot();
});
```

**Useful for:** detecting unintended UI changes, simple/static components.
**Not useful for:** complex components (noisy diffs), frequently changing UI (constant snapshot updates), testing logic or behavior.

Developers often blindly update snapshots, reducing their value. Prefer explicit assertions.

---

**121. How do you test async behavior with `waitFor` and `findBy`?**

```jsx
// findBy — queries that wait for element to appear (returns promise)
const button = await screen.findByRole("button", { name: "Submit" });

// waitFor — waits for assertion to pass
await waitFor(() => {
  expect(screen.getByText("Success")).toBeInTheDocument();
});

// waitFor with timeout
await waitFor(() => expect(mockFn).toHaveBeenCalled(), { timeout: 3000 });

// waitForElementToBeRemoved
await waitForElementToBeRemoved(() => screen.queryByText("Loading..."));
```

`findBy` = `waitFor` + `getBy`. Use `findBy` when waiting for elements; use `waitFor` for other async assertions.

---

**122. How do you mock a module or function in Jest?**

```javascript
// Mock entire module
jest.mock("./api", () => ({
  fetchUsers: jest.fn().mockResolvedValue([{ id: 1, name: "Alice" }]),
}));

// Mock specific function
import { fetchUsers } from "./api";
jest.mock("./api");
(fetchUsers as jest.Mock).mockResolvedValue([]);

// Inline mock
const mockFn = jest.fn();
mockFn.mockReturnValue(42);
mockFn.mockResolvedValue("async result");

// Spy on existing method
const spy = jest.spyOn(console, "log").mockImplementation();
// ... test ...
spy.mockRestore();
```

---

**123. What is the difference between `userEvent` and `fireEvent`?**

| | `fireEvent` | `userEvent` |
|---|---|---|
| Behavior | Dispatches single DOM event | Simulates full user interaction |
| Typing | Fires change event directly | Fires keyDown, keyPress, keyUp, input, change |
| Click | Just fires click | Fires pointerDown, mouseDown, pointerUp, mouseUp, click |
| Realism | Low | High |

```jsx
// fireEvent — one event
fireEvent.change(input, { target: { value: "hello" } });

// userEvent — realistic interaction
await userEvent.type(input, "hello"); // fires events for each keystroke
```

Always prefer `userEvent` for more realistic tests.

---

### Build Tools & Ecosystem

**124. What is Vite? Why is it faster than Webpack for development?**

Vite uses **native ES modules** in development — the browser requests modules on demand, so Vite doesn't need to bundle anything upfront.

| Feature | Vite (dev) | Webpack (dev) |
|---------|-----------|--------------|
| Startup | Instant (no bundling) | Slow (bundles everything) |
| HMR | Updates single module | Re-bundles changed chunk |
| Serving | Native ESM | Dev server + bundle |

For production, Vite uses **Rollup** (or Rolldown) to bundle optimized output.

---

**125. Explain the difference between Babel and SWC.**

Both transform modern JavaScript/TypeScript to compatible code:

| Feature | Babel | SWC |
|---------|-------|-----|
| Language | JavaScript | Rust |
| Speed | Slower | 20-70x faster |
| Plugin ecosystem | Massive | Growing |
| Used by | CRA, many tools | Vite, Next.js, Turbopack |

SWC is a drop-in replacement for Babel in most cases, significantly improving build times.

---

**126. How do environment variables work in Vite vs Create React App?**

```bash
# .env file
VITE_API_URL=https://api.example.com      # Vite — must start with VITE_
REACT_APP_API_URL=https://api.example.com  # CRA — must start with REACT_APP_

# Usage
import.meta.env.VITE_API_URL              # Vite
process.env.REACT_APP_API_URL             # CRA
```

Only prefixed variables are exposed to the client bundle. Never put secrets in frontend env vars.

---

**127. What is tree shaking and how does it work?**

Tree shaking removes unused exports from the final bundle. Bundlers analyze `import`/`export` statements (static analysis of ES modules) to determine what's actually used.

```javascript
// utils.js
export function used() { return "yes"; }
export function unused() { return "no"; } // removed from bundle

// app.js
import { used } from "./utils"; // only `used` is bundled
```

Requirements: ES modules (not CommonJS), no side effects, dead code elimination enabled.

---

**128. How do you set up ESLint and Prettier for a React project?**

```bash
npm install -D eslint prettier eslint-config-prettier eslint-plugin-react-hooks
```

```json
// .eslintrc.json
{
  "extends": [
    "eslint:recommended",
    "plugin:react-hooks/recommended",
    "prettier"
  ]
}

// .prettierrc
{
  "semi": true,
  "singleQuote": true,
  "trailingComma": "all",
  "printWidth": 100
}
```

`eslint-config-prettier` disables ESLint rules that conflict with Prettier. Run Prettier for formatting, ESLint for code quality.

---

**129. What is a monorepo? Name tools used to manage monorepos.**

A monorepo is a single repository containing multiple related projects/packages. Benefits: shared code, atomic changes across packages, unified CI/CD.

Tools:
- **Nx** — full-featured, great for large teams (used in enterprise, including this codebase!)
- **Turborepo** — caching-focused, simple setup
- **Lerna** — original monorepo tool, now maintained by Nx
- **pnpm workspaces** — lightweight, built into package manager
- **Yarn workspaces** — similar to pnpm

---

### Next.js

**130. What is the difference between SSR, SSG, ISR, and CSR?**

| Strategy | When HTML is generated | Use case |
|----------|----------------------|----------|
| **CSR** (Client-Side Rendering) | In browser, after JS loads | SPAs, dashboards |
| **SSR** (Server-Side Rendering) | On each request, on server | Personalized pages, real-time data |
| **SSG** (Static Site Generation) | At build time | Blog posts, docs, marketing pages |
| **ISR** (Incremental Static Regeneration) | At build time + revalidated periodically | Product pages, frequently updated content |

---

**131. Explain the difference between Pages Router and App Router.**

| Feature | Pages Router | App Router (Next.js 13+) |
|---------|-------------|--------------------------|
| Directory | `pages/` | `app/` |
| Components | All client by default | Server components by default |
| Data fetching | `getServerSideProps`, `getStaticProps` | `async` components, `fetch()` |
| Layouts | `_app.js`, `_document.js` | `layout.tsx` (nested) |
| Loading UI | Manual | `loading.tsx` (automatic) |
| Error handling | `_error.js` | `error.tsx` (per-route) |

---

**132. What are React Server Components? How are they different from client components?**

| Feature | Server Components | Client Components |
|---------|-------------------|-------------------|
| Render | On the server only | On client (and server for SSR) |
| JS shipped | None (zero bundle) | Yes |
| State/hooks | Cannot use | Can use |
| Event handlers | Cannot use | Can use |
| Data access | Direct DB/filesystem access | Via API |
| Default in App Router | Yes | Need `"use client"` directive |

Server components are great for data-heavy, non-interactive parts. Client components for interactivity.

---

**133. When would you choose Next.js over a plain React SPA?**

Choose Next.js when you need: SEO, fast initial load (SSR/SSG), image optimization, API routes, file-based routing, or ISR.

Stick with plain React SPA when: it's a dashboard/internal tool, SEO doesn't matter, you want full control over the build setup, or the app is purely client-side.

---

**134. How do API routes work in Next.js?**

```javascript
// Pages Router: pages/api/users.js
export default function handler(req, res) {
  if (req.method === "GET") {
    res.status(200).json([{ id: 1, name: "Alice" }]);
  }
}

// App Router: app/api/users/route.ts
export async function GET() {
  return Response.json([{ id: 1, name: "Alice" }]);
}
export async function POST(request) {
  const body = await request.json();
  return Response.json(body, { status: 201 });
}
```

---

**135. How does `next/image` optimize images?**

- **Lazy loading** by default (only loads when near viewport)
- **Automatic resizing** based on device (serves smaller images on mobile)
- **Modern formats** (WebP, AVIF) when browser supports it
- **Blur placeholder** while loading
- **Prevents layout shift** (requires width/height or `fill`)

```jsx
import Image from "next/image";
<Image src="/hero.jpg" width={800} height={400} alt="Hero" priority />
```

---

### Web Fundamentals

**136. Explain the Critical Rendering Path.**

The browser's process to turn HTML/CSS/JS into pixels:

1. **Parse HTML** → build DOM tree
2. **Parse CSS** → build CSSOM tree
3. **Combine** DOM + CSSOM → Render Tree
4. **Layout** — calculate positions and sizes
5. **Paint** — fill in pixels
6. **Composite** — layer composition

Optimize by: minimizing render-blocking resources, deferring non-critical CSS/JS, using `async`/`defer` on scripts, reducing DOM size.

---

**137. What is CORS? How do you handle it in development?**

CORS (Cross-Origin Resource Sharing) is a security mechanism that restricts cross-origin HTTP requests. Browsers block requests to different origins unless the server sends proper CORS headers.

```
Access-Control-Allow-Origin: https://myapp.com
Access-Control-Allow-Methods: GET, POST
Access-Control-Allow-Headers: Content-Type, Authorization
```

In development:
- **Proxy** in Vite/Webpack config (forwards requests to avoid CORS)
- **CORS middleware** on the backend
- Browser extension (not recommended)

---

**138. What is the difference between cookies, localStorage, and sessionStorage?**

| Feature | Cookies | localStorage | sessionStorage |
|---------|---------|-------------|----------------|
| Size | ~4KB | ~5-10MB | ~5-10MB |
| Sent to server | Yes (every request) | No | No |
| Expiry | Configurable | Never (manual) | Tab close |
| Scope | Domain + path | Origin | Origin + tab |
| Accessible | Server + client | Client only | Client only |

Use cookies for auth tokens (with `httpOnly`, `secure`). Use localStorage for preferences. Use sessionStorage for temporary tab-specific data.

---

**139. Explain Web Vitals: LCP, FID/INP, CLS.**

| Metric | What it measures | Good score |
|--------|-----------------|------------|
| **LCP** (Largest Contentful Paint) | Loading speed — when largest element renders | < 2.5s |
| **INP** (Interaction to Next Paint) | Responsiveness — delay between user action and visual response (replaced FID) | < 200ms |
| **CLS** (Cumulative Layout Shift) | Visual stability — unexpected layout shifts | < 0.1 |

Improve LCP: optimize images, preload critical resources.
Improve INP: reduce JS execution time, use `useTransition`.
Improve CLS: set image dimensions, avoid injecting content above the fold.

---

**140. What are ARIA roles? Why is accessibility important?**

ARIA (Accessible Rich Internet Applications) roles tell assistive technologies what an element is:

```jsx
<div role="alert">Error occurred!</div>
<nav aria-label="Main navigation">...</nav>
<button aria-expanded={isOpen} aria-controls="menu">Menu</button>
<div role="dialog" aria-modal="true">...</div>
```

Accessibility matters because: it's the right thing to do, it's legally required in many jurisdictions, it improves SEO, and it benefits all users (keyboard users, screen reader users, users with slow connections).

---

**141. How do you make a React application SEO-friendly?**

- Use **SSR or SSG** (Next.js) — search engines need HTML content
- Add proper **meta tags** (`title`, `description`, Open Graph)
- Use **semantic HTML** (`<h1>`, `<nav>`, `<main>`, `<article>`)
- Implement **structured data** (JSON-LD)
- Ensure **fast loading** (LCP < 2.5s)
- Create a **sitemap** and `robots.txt`
- Use **proper heading hierarchy**
- Handle **canonical URLs** for duplicate content

---

**142. What are service workers? What is a PWA?**

A **service worker** is a script that runs in the background (separate thread), enabling offline support, push notifications, and background sync.

A **PWA** (Progressive Web App) uses service workers + a manifest file to provide an app-like experience: installable, works offline, push notifications.

```javascript
// Register service worker
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/sw.js");
}
```

---

**143. Explain the difference between HTTP/1.1 and HTTP/2.**

| Feature | HTTP/1.1 | HTTP/2 |
|---------|----------|--------|
| Connections | One request per connection (or keep-alive) | Multiplexed (many requests on one connection) |
| Header compression | None | HPACK compression |
| Server push | No | Yes (server can proactively send resources) |
| Binary | No (text-based) | Yes (binary framing) |
| Performance | Domain sharding, sprite sheets needed | Much faster for many assets |

HTTP/2 eliminates the need for bundling tricks (domain sharding, sprite sheets, CSS concatenation).

---

### Architecture & Patterns

**144. How do you structure a large React application?**

```
src/
├── features/          # feature-based modules
│   ├── auth/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── index.ts
│   ├── dashboard/
│   └── settings/
├── shared/            # shared utilities
│   ├── components/    # reusable UI (Button, Modal)
│   ├── hooks/
│   ├── utils/
│   └── types/
├── app/               # app-level setup
│   ├── router.tsx
│   ├── providers.tsx
│   └── store.ts
└── pages/             # route entry points
```

Key principles: feature-based grouping, colocate related code, keep shared code minimal, clear public APIs per feature.

---

**145. What is feature-based folder structure?**

Group files by **feature/domain** rather than by type:

```
// BAD: grouped by type
src/components/UserCard.tsx
src/hooks/useUser.ts
src/services/userApi.ts

// GOOD: grouped by feature
src/features/users/
├── UserCard.tsx
├── useUser.ts
├── userApi.ts
└── index.ts
```

Benefits: easier to find related code, features are self-contained, easier to delete/refactor a feature, scales well.

---

**146. How do you handle error boundaries in a production app?**

```jsx
import { ErrorBoundary } from "react-error-boundary";

function ErrorFallback({ error, resetErrorBoundary }) {
  return (
    <div>
      <h2>Something went wrong</h2>
      <pre>{error.message}</pre>
      <button onClick={resetErrorBoundary}>Try again</button>
    </div>
  );
}

// Wrap at multiple levels for granular error handling
<ErrorBoundary FallbackComponent={ErrorFallback} onError={logToService}>
  <App />
</ErrorBoundary>

// Per-feature boundaries
<ErrorBoundary FallbackComponent={ChartError}>
  <Dashboard />
</ErrorBoundary>
```

Best practices: multiple boundaries at different levels, log errors to a service (Sentry, DataDog), provide retry mechanisms, show user-friendly messages.

---

**147. Explain separation of concerns in React (hooks, services, components).**

```
components/  → Pure UI, receives data via props
hooks/       → Stateful logic, data fetching, subscriptions
services/    → API calls, data transformation, business logic
utils/       → Pure helper functions (formatting, validation)
types/       → TypeScript interfaces and types
```

```jsx
// service — pure function, no React
const userService = {
  getUsers: () => fetch("/api/users").then(r => r.json()),
};

// hook — bridges service and component
function useUsers() {
  return useQuery({ queryKey: ["users"], queryFn: userService.getUsers });
}

// component — only rendering
function UserList() {
  const { data: users } = useUsers();
  return users?.map(u => <UserCard key={u.id} {...u} />);
}
```

---

**148. What is atomic design? How would you apply it?**

Atomic design organizes components into 5 levels:

1. **Atoms** — smallest building blocks (Button, Input, Label, Icon)
2. **Molecules** — groups of atoms (SearchBar = Input + Button)
3. **Organisms** — complex sections (Header = Logo + Nav + SearchBar)
4. **Templates** — page layouts with placeholder content
5. **Pages** — templates filled with real data

```
components/
├── atoms/       (Button, Input, Badge)
├── molecules/   (SearchBar, FormField)
├── organisms/   (Navbar, UserCard, Sidebar)
├── templates/   (DashboardLayout)
└── pages/       (DashboardPage)
```

---

**149. How do you handle global error handling in React?**

1. **Error boundaries** for render errors (see Q146)
2. **Window error handler** for unhandled JS errors:
```javascript
window.addEventListener("error", (event) => logToService(event.error));
window.addEventListener("unhandledrejection", (event) => logToService(event.reason));
```
3. **API error interceptor** for network errors (axios interceptors)
4. **Global error state** or toast notifications for user-visible errors

---

**150. How do you implement feature flags in React?**

```jsx
const FeatureFlagContext = createContext({});

function FeatureFlagProvider({ children }) {
  const [flags, setFlags] = useState({});
  useEffect(() => {
    fetch("/api/feature-flags").then(r => r.json()).then(setFlags);
  }, []);
  return <FeatureFlagContext.Provider value={flags}>{children}</FeatureFlagContext.Provider>;
}

function useFeatureFlag(flag) {
  const flags = useContext(FeatureFlagContext);
  return flags[flag] ?? false;
}

// Usage
function Dashboard() {
  const showNewChart = useFeatureFlag("new-chart");
  return showNewChart ? <NewChart /> : <OldChart />;
}
```

For production: use services like LaunchDarkly, Unleash, or Flagsmith.

---

### Behavioral / Scenario

**151. Walk me through a React project you built. What challenges did you face?**

*Personalize this.* Structure: "I built [what] using [stack]. The main challenges were [challenges]. I solved them by [solutions]. Key outcomes: [metrics]."

---

**152. How do you approach debugging a performance issue in React?**

1. **React DevTools Profiler** — identify which components re-render excessively
2. **Chrome Performance tab** — flame chart, long tasks, layout thrashing
3. **Lighthouse** — Web Vitals audit
4. **React.memo** — wrap expensive components that re-render with same props
5. **Code splitting** — lazy load heavy routes/components
6. **Virtualization** — for long lists
7. **Bundle analysis** — identify large dependencies

---

**153. Describe a challenging bug you solved in a React application.**

*Personalize this.* Use STAR: Situation, Task, Action, Result. Good bugs to discuss: stale closures, race conditions in data fetching, memory leaks from uncleared subscriptions, infinite re-render loops.

---

**154. How do you decide when to introduce a new library vs build in-house?**

Consider: maintenance burden, bundle size, team expertise, how well it fits, community support, license. For small/specific needs, build in-house. For complex, well-solved problems (forms, state management, dates), use established libraries.

---

**155. How do you handle code reviews? What do you look for?**

- Correctness: does it solve the problem?
- Edge cases and error handling
- Performance implications
- Readability and naming
- Test coverage
- Accessibility
- No unnecessary complexity
- Consistent with codebase conventions

---

**156. How do you keep up with the React ecosystem?**

React blog, Twitter/X (Dan Abramov, React core team), newsletters (This Week in React, Bytes.dev), YouTube (Theo, Jack Herrington), conferences (React Conf), GitHub release notes, building side projects.

---

**157. Tell me about a time you refactored legacy React code.**

*Personalize this.* Common refactors: class components to hooks, prop drilling to context/state management, extracting custom hooks, migrating to TypeScript, upgrading React Router versions.

---

**158. How do you handle disagreements about technical decisions in a team?**

Present data and trade-offs objectively, prototype both approaches if time allows, consider team familiarity and maintenance cost, defer to the person closest to the problem, document the decision and reasoning (ADR). Ultimately, align on a decision and commit as a team.
