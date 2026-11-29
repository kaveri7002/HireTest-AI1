import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';

function Home(){
  return <div className="p-8"><h1 className="text-3xl font-bold">HireTest AI</h1><p className="mt-4">Job portal and AI testing dashboard.</p></div>
}

export default function App(){
  return (
    <Router>
      <nav className="bg-gray-800 p-4">
        <ul className="flex space-x-4">
          <li><Link className="text-white" to="/">Home</Link></li>
          {/* Add more navigation links here */}
        </ul>
      </nav>
      <Routes>
        <Route path="/" element={<Home/>} />
        {/* Add more routes for dashboards, login, etc. */}
      </Routes>
    </Router>
  );
}
