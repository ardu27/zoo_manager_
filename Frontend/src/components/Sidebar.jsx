import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';
import { LanguageContext } from '../context/LanguageContext';

const Sidebar = () => {
    const { user } = useContext(AuthContext);
    const { t } = useContext(LanguageContext);

    if (!user || user.role === 'visitor') return null;

    return (
        <aside className="sidebar">
            <ul>
                <li><Link to="/">{t('dashboard')}</Link></li>
                {(user.role === 'employee' || user.role === 'manager' || user.role === 'admin') && (
                    <li><Link to="/employee">{t('animals_export')}</Link></li>
                )}
                {(user.role === 'manager' || user.role === 'admin') && (
                    <li><Link to="/manager">{t('statistics')}</Link></li>
                )}
                {user.role === 'admin' && (
                    <li><Link to="/admin">{t('users')}</Link></li>
                )}
            </ul>
        </aside>
    );
};

export default Sidebar;
