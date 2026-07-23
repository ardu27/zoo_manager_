import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';
import { LanguageContext } from '../context/LanguageContext';
import LanguageSwitcher from './LanguageSwitcher';

const Navbar = () => {
    const { user, logout } = useContext(AuthContext);
    const { t } = useContext(LanguageContext);

    return (
        <nav className="navbar">
            <Link to="/" className="logo">ZooManager</Link>
            <div className="nav-actions">
                <LanguageSwitcher />
                {user ? (
                    <div className="user-menu">
                        <span>[{user.role.toUpperCase()}] {user.username}</span>
                        <button onClick={logout} className="btn-logout">{t('logout')}</button>
                    </div>
                ) : (
                    <Link to="/login" className="btn-login">{t('login')}</Link>
                )}
            </div>
        </nav>
    );
};

export default Navbar;
