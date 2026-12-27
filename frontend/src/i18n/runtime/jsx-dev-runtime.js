import * as R from "react/jsx-dev-runtime";
import { translateProps } from "./wrap.js";

export const Fragment = R.Fragment;
export const jsxDEV = (type, props, key, many, ...rest) => R.jsxDEV(type, translateProps(type, props, many), key, many, ...rest);
