const parserType = document.getElementById('parserType');
const parserInput = document.getElementById('parserInput');
const parseFieldsButton = document.getElementById('parseFields');
const parserResult = document.getElementById('fieldParserResult');

function normalizeHex(value) {
    return value.replace(/[^0-9a-fA-F]/g, '').toLowerCase();
}

function bytesFromHex(value) {
    const hex = normalizeHex(value);
    const bytes = [];
    for (let index = 0; index < hex.length; index += 2) {
        const pair = hex.slice(index, index + 2);
        if (pair.length === 2) bytes.push(parseInt(pair, 16));
    }
    return bytes;
}

function valueForField(bytes, field) {
    const slice = bytes.slice(field.offset, field.offset + field.size);
    if (slice.length < field.size) return '数据不足';
    if (field.name === 'Source' || field.name === 'Destination') {
        return slice.join('.');
    }
    if (field.name === 'Version/IHL') {
        return `Version ${slice[0] >> 4}, IHL ${(slice[0] & 0x0f) * 4} bytes`;
    }
    if (field.name === 'Flags') {
        const names = [
            [0x80, 'CWR'],
            [0x40, 'ECE'],
            [0x20, 'URG'],
            [0x10, 'ACK'],
            [0x08, 'PSH'],
            [0x04, 'RST'],
            [0x02, 'SYN'],
            [0x01, 'FIN'],
        ];
        const active = names.filter(([mask]) => slice[0] & mask).map(([, name]) => name);
        return active.length ? active.join(', ') : '无标志';
    }
    return `0x${slice.map((byte) => byte.toString(16).padStart(2, '0')).join('')} (${slice.reduce((acc, byte) => acc * 256 + byte, 0)})`;
}

function setParserSample() {
    const parser = FIELD_PARSERS[parserType.value];
    parserInput.value = parser.sample;
    parseFields();
}

function parseFields() {
    const parser = FIELD_PARSERS[parserType.value];
    const bytes = bytesFromHex(parserInput.value);
    parserResult.innerHTML = parser.fields.map((field) => `
        <tr>
            <td class="field-name">${field.name}</td>
            <td>${field.offset} / ${field.size} byte</td>
            <td>${valueForField(bytes, field)}</td>
            <td>${field.desc}</td>
        </tr>
    `).join('');
}

function initFieldParser() {
    parserType.innerHTML = Object.entries(FIELD_PARSERS).map(([key, parser]) => (
        `<option value="${key}">${parser.title}</option>`
    )).join('');
    parserType.addEventListener('change', setParserSample);
    parseFieldsButton.addEventListener('click', parseFields);
    setParserSample();
}

initFieldParser();
