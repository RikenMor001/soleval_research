
    // SPDX-Lincense-Identifier: MIT
    pragma solidity ^0.8.20;

    contract Reference_Solutionfunction pack_2_22(bytes2 left, bytes22 right) internal pure returns (bytes24 result) {
        assembly ("memory-safe") {
            left := and(left, shl(240, not(0)))
            right := and(right, shl(80, not(0)))
            result := or(left, shr(16, right))
        }
    } {
        function pack_2_22(bytes2 left, bytes22 right) internal pure returns (bytes24 result) {
        assembly ("memory-safe") {
            left := and(left, shl(240, not(0)))
            right := and(right, shl(80, not(0)))
            result := or(left, shr(16, right))
        }
    }
        
    function pack(
        bytes2 left,
        bytes22 right
    ) external pure returns (bytes24) {
    return pack_2_22(left, right)
    }

    }
f