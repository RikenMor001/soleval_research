
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_22_3 {

    function pack_2_22(bytes2 left, bytes22 right) internal pure returns (bytes24 result) {
    assembly {
        result := or(shl(176, left), shl(0, right))
    }
}

    
    function pack(
        bytes2 left,
        bytes22 right
    ) external pure returns (bytes24) {
        return pack_2_22(left, right);
    }


}
