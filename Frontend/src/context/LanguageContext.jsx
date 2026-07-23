import React, { createContext, useState, useEffect } from 'react';
import ro from '../i18n/ro.json';
import en from '../i18n/en.json';
import fr from '../i18n/fr.json';

const translations = { ro, en, fr };

export const LanguageContext = createContext();

export const LanguageProvider = ({ children }) => {
    const [lang, setLang] = useState(localStorage.getItem('lang') || 'en');

    useEffect(() => { localStorage.setItem('lang', lang); }, [lang]);

    const t = (key) => {
        return translations[lang][key] || key;
    };

    return (
        <LanguageContext.Provider value={{ lang, setLang, t }}>
            {children}
        </LanguageContext.Provider>
    );
};
