import React, { useContext } from 'react';
import { LanguageContext } from '../context/LanguageContext';

const FilterBar = ({ filters, onChange, onClear }) => {
    const { t } = useContext(LanguageContext);
    const hasActiveFilters = filters.some(f => f.value !== '');
    return (
        <div className="filter-bar">
            {filters.map(f => (
                <select key={f.key} value={f.value} onChange={(e) => onChange(f.key, e.target.value)}>
                    <option value="">{t('all')} {t(f.label.toLowerCase())}</option>
                    {f.options.map(opt => <option key={opt} value={opt}>{opt}</option>)}
                </select>
            ))}
            {hasActiveFilters && <button onClick={onClear} className="btn-clear">{t('clear_filters')}</button>}
        </div>
    );
};

export default FilterBar;
