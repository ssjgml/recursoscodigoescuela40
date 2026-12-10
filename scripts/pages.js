let catalogRequest;

function matchAge(value, selection) {
    if (value === selection) return true;
    const requested = /^(\d{1,2})(?: años)?$/.exec(selection);
    const available = /^(\d{1,2})(?:[-–](\d{1,2})|(\+))?(?: años)?$/.exec(value);
    if (!requested || !available) return false;
    const age = Number(requested[1]);
    return age >= Number(available[1])
        && (available[3] || age <= Number(available[2] ?? available[1]));
}

function matchesFilter(row, field, selected, multi) {
    const value = row[field];
    if (field === 'Edad') return matchAge(value, selected);
    if (field === 'UsoDispositivo' && ['Físico', 'Simulado'].includes(selected)) {
        return value === selected || value === 'Ambos';
    }
    return multi.includes(field) ? value.split(' | ').includes(selected) : value === selected;
}

async function fetchJson(url, params) {
    catalogRequest ??= fetch('./catalog.json').then(response => {
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return response.json();
    }).catch(error => {
        catalogRequest = undefined;
        throw error;
    });
    const catalog = await catalogRequest;
    const stage = params.get('etapa');
    if (url === '/api/filters') return catalog.stages[stage] ?? catalog.options;

    const level = params.get('nivel');
    if (level && catalog.levels[stage] && !catalog.levels[stage].includes(level)) return [];
    const query = (params.get('q') ?? '').trim().toLowerCase().normalize('NFD').replace(/\p{M}/gu, '');
    const selected = [...params].filter(([key]) => key in catalog.fields);
    return catalog.records.filter((row, index) =>
        (!query || catalog.search[index].includes(query)) &&
        selected.every(([key, value]) => matchesFilter(row, catalog.fields[key], value, catalog.multi))
    );
}
