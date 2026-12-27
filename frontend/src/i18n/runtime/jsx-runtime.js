import * as R from "react/jsx-runtime";
import { translateProps } from "./wrap.js";

export const Fragment = R.Fragment;
export const jsx = (type, props, key) => R.jsx(type, translateProps(type, props), key);
export const jsxs = (type, props, key) => R.jsxs(type, translateProps(type, props, true), key);
