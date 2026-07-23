import React, { useContext } from 'react';
import { LanguageContext } from '../context/LanguageContext';

const LanguageSwitcher = () => {
    const { lang, setLang } = useContext(LanguageContext);
    return (
        <div className="language-switcher">
            <button className={lang === 'ro' ? 'active' : ''} onClick={() => setLang('ro')}>🇷🇴</button>
            <button className={lang === 'en' ? 'active' : ''} onClick={() => setLang('en')}>🇬🇧</button>
            <button className={lang === 'fr' ? 'active' : ''} onClick={() => setLang('fr')}>🇫🇷</button>
        </div>
    );
};

export default LanguageSwitcher;
