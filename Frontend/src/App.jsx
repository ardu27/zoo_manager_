import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { LanguageProvider } from './context/LanguageContext';
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import ProtectedRoute from './components/ProtectedRoute';

import PublicGallery from './pages/PublicGallery';
import AnimalDetail from './pages/AnimalDetail';
import Login from './pages/Login';
import EmployeeDashboard from './pages/EmployeeDashboard';
import ManagerDashboard from './pages/ManagerDashboard';
import AdminDashboard from './pages/AdminDashboard';

import UserNotification from './components/UserNotification';

import './App.css';

function App() {
    return (
        <AuthProvider>
            <LanguageProvider>
                <Router>
                    <div className="app-container">
                        <Navbar />
                        <UserNotification />
                        <div className="main-layout">
                            <Sidebar />
                            <main className="content">
                                <Routes>
                                    <Route path="/" element={<PublicGallery />} />
                                    <Route path="/animals/:id" element={<AnimalDetail />} />
                                    <Route path="/login" element={<Login />} />
                                    <Route path="/employee" element={
                                        <ProtectedRoute allowedRoles={['employee', 'manager', 'admin']}>
                                            <EmployeeDashboard />
                                        </ProtectedRoute>
                                    } />
                                    <Route path="/manager" element={
                                        <ProtectedRoute allowedRoles={['manager', 'admin']}>
                                            <ManagerDashboard />
                                        </ProtectedRoute>
                                    } />
                                    <Route path="/admin" element={
                                        <ProtectedRoute allowedRoles={['admin']}>
                                            <AdminDashboard />
                                        </ProtectedRoute>
                                    } />
                                </Routes>
                            </main>
                        </div>
                    </div>
                </Router>
            </LanguageProvider>
        </AuthProvider>
    );
}

export default App;
