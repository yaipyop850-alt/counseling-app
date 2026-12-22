/* 색은 모두 template.html의 CSS 변수(밝은/어두운 화면)를 가리킨다. 여기에는 색 값을 직접 쓰지 않는다. */
const v = n => `var(--${n})`;
module.exports = {
  content: ['./template.html'],
  theme: {
    colors: {
      transparent: 'transparent', current: 'currentColor', scrim: 'rgba(0,0,0,.55)',
      bg: v('bg'), fg: v('fg'), tile: v('tile'), row: v('row'), pill: v('pill'), field: v('field'),
      edge: v('edge'), line: v('line'), muted: v('muted'), on: v('on'), onfg: v('onfg'),
      fill: v('fill'), onfill: v('onfill'),
      primary: v('violet'), teal: v('teal'), coral: v('coral'), yellow: v('yellow'),
    },
    fontSize: { xs: ['15px', '1.45'], sm: ['16px', '1.5'], base: ['18px', '1.5'], lg: ['20px', '1.4'], xl: ['23px', '1.3'], '2xl': ['28px', '1.25'], '3xl': ['34px', '1.2'], '4xl': ['40px', '1.1'] },
    borderRadius: { none: '0', DEFAULT: '10px', md: '12px', lg: '14px', xl: '18px', full: '999px' },
    extend: { fontFamily: { sans: ['Pretendard', 'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', 'system-ui', 'sans-serif'] } },
  },
};
