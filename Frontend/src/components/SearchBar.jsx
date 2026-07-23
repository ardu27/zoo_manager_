import React, { useContext } from 'react';
import { LanguageContext } from '../context/LanguageContext';

const SearchBar = ({ value, onChange }) => {
    const { t } = useContext(LanguageContext);
    return (
        <input 
            type="text" 
            className="search-bar" 
            placeholder={t('search')} 
            value={value} 
            onChange={e => onChange(e.target.value)} 
        />
    );
};

export default SearchBar;
